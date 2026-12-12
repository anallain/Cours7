from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Permission personnalisée pour n'autoriser que les propriétaires d'un objet
    à le modifier.
    Les accès en lecture sont autorisés pour tout le monde, même les utilisateurs
    non authentifiés.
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
        return obj.author == request.user


class IsAuthorOrEditorOrReadOnly(permissions.BasePermission):
    """
    Permission personnalisée pour n'autoriser que les auteurs et éditeurs d'un objet à le modifier.
    Les accès en lecture sont autorisés pour tout le monde, même les utilisateurs non authentifiés.
    """

    def has_object_permission(self, request, view, obj):
        # La permission de lecture est accordée pour toute requête,
        # donc nous autorisons toujours les requêtes GET, HEAD ou OPTIONS.
        # SAFE_METHODS est un tuple fourni par DRF contenant ('GET', 'HEAD', 'OPTIONS').
        if request.method in permissions.SAFE_METHODS:
            return True
        """ if request.user in obj.editors:
            return True
        return obj.owner == request.user """
        is_author = obj.author == request.user
        is_editor = request.user in obj.editors.all()

        return is_author or is_editor

    
