import datetime
from django.utils import timezone
from rest_framework import permissions

from .models import Note

class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Permission personnalisée pour n'autoriser que les propriétaires d'un objet
    à le modifier.
    Les accès en lecture sont autorisés pour tout le monde, même les utilisateurs
    non authentifiés.
    Permission composite :
    - La lecture est autorisée pour tous.
    - L'écriture est autorisée pour le propriétaire OU un modérateur.
    """

    def has_object_permission(self, request, view, obj):
        # La permission de lecture est accordée pour toute requête,
        # donc nous autorisons toujours les requêtes GET, HEAD ou OPTIONS.
        # SAFE_METHODS est un tuple fourni par DRF contenant ('GET', 'HEAD', 'OPTIONS').
        if request.method in permissions.SAFE_METHODS:
            return True

        # Si nous arrivons ici, c'est que la méthode n'est pas "sûre".
        # C'est donc une requête d'écriture (POST, PUT, PATCH, DELETE).
        # Nous devons vérifier que l'utilisateur est bien le propriétaire de l'objet.

        # Cette ligne est le cœur de notre logique de permission.
        # Nous supposons que l'instance de modèle 'obj' a un attribut 'owner'
        # qui est une clé étrangère vers le modèle User.
        return obj.owner == request.user


class HasNoteCreationQuota(permissions.BasePermission):
    """
    Permission qui vérifie si un utilisateur a le droit de créer une nouvelle note
    en fonction de son abonnement et de son quota mensuel.
    """
    message = "Vous avez atteint votre quota de création de notes pour ce mois-ci."

    def has_permission(self, request, view):
        # Cette permission ne s'applique qu'à l'action de création.
        # Pour les autres actions (GET, PUT, DELETE), on laisse passer.
        # L'action est disponible dans les ViewSets via `view.action`.
        if view.action != 'create':
            return True

        # On récupère l'utilisateur qui fait la requête.
        user = request.user

        # Si l'utilisateur est Premium ou Entreprise, il a un quota illimité.
        if user.subscription_type in [user.SubscriptionChoices.PREMIUM, user.SubscriptionChoices.ENTERPRISE]:
            return True

        # Si l'utilisateur est en plan Gratuit, on vérifie son quota.
        if user.subscription_type == user.SubscriptionChoices.FREE:
            # On calcule le début du mois en cours.
            now = timezone.now()
            start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)

            # On compte combien de notes l'utilisateur a déjà créées ce mois-ci.
            notes_this_month = Note.objects.filter(
                owner=user,
                created_at__gte=start_of_month
            ).count()

            # La limite pour les utilisateurs gratuits est de 5.
            quota_limit = 5

            # On retourne True si le nombre de notes est inférieur à la limite.
            return notes_this_month < quota_limit

        # Par sécurité, si aucun des cas ne correspond, on refuse.
        return False


class IsEnterpriseSubscriber(permissions.BasePermission):
    """
    N'autorise l'accès qu'aux utilisateurs avec un abonnement Entreprise.
    """
    message = "Cette fonctionnalité est réservée aux abonnés Entreprise."

    def has_permission(self, request, view):
        # On s'assure que l'utilisateur est authentifié avant de vérifier son abonnement.
        if not request.user.is_authenticated:
            return False
        return request.user.subscription_type == request.user.SubscriptionChoices.ENTERPRISE

class HasActiveAccountStatus(permissions.BasePermission):
    """
    N'autorise les actions d'écriture que si le compte de l'utilisateur est actif.
    """
    message = "Votre compte n'est pas actif. Veuillez mettre à jour votre abonnement."

    def has_permission(self, request, view):
        # La lecture est toujours autorisée.
        if request.method in permissions.SAFE_METHODS:
            return True

        # Pour les actions d'écriture, on vérifie le statut du compte.
        if not request.user.is_authenticated:
            return False
        return request.user.account_status == request.user.AccountStatusChoices.ACTIVE


class IsEmailVerified(permissions.BasePermission):
    """
    N'autorise que les utilisateurs ayant vérifié leur email à créer une note
    Permission qui vérifie si l'email de l'utilisateur a été vérifié.
    Ne s'applique qu'aux actions d'écriture.
    """
    message = "Vous devez vérifier votre adresse email avant de pouvoir créer ou modifier une note."
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        """ if not request.user.is_authenticated:
            return False
        return request.user.email_verified """
        # Pour les autres méthodes, on vérifie si l'utilisateur est authentifié
        # et si son email est vérifié.
        return request.user.is_authenticated and request.user.email_verified


class IsInGroup(permissions.BasePermission):
    """
    Permission qui vérifie si un utilisateur appartient à un ou plusieurs groupes spécifiés.
    """
    def __init__(self, *groups):
        self.groups = groups

    def has_permission(self, request, view):
        # On s'assure que l'utilisateur est authentifié.
        if not request.user or not request.user.is_authenticated:
            return False

        # On vérifie si l'utilisateur appartient à au moins un des groupes requis.
        # request.user.groups.filter(...) fait une requête efficace à la base de données.
        # name__in est une recherche qui vérifie si le nom du groupe est dans notre liste.
        # .exists() retourne True si la requête trouve au moins un résultat, False sinon.
        return request.user.groups.filter(name__in=self.groups).exists()

    # Note : Cette permission est au niveau de la vue.
    # Pour une permission de groupe au niveau de l'objet, la logique serait ici.
    # Mais pour un modérateur, le droit est généralement global.
    # def has_object_permission(self, request, view, obj):
    #     ...



class IsOwnerOrModerator(permissions.BasePermission):
    """
    Permission composite :
    - La lecture est autorisée pour tous.
    - L'écriture est autorisée pour le propriétaire OU un modérateur.
    """
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True

        is_owner = obj.owner == request.user
        is_moderator = request.user.groups.filter(name='Modérateurs').exists()

        return is_owner or is_moderator













