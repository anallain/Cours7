from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Article
from .serializers import ArticleSerializer
from .permissions import IsOwnerOrReadOnly, IsAuthorOrEditorOrReadOnly

class ArticleViewSet(viewsets.ModelViewSet):
    #permission_classes = [IsOwnerOrReadOnly, IsAuthorOrEditorOrReadOnly]
    serializer_class = ArticleSerializer
    queryset = Article.objects.all()    
    # Nous allons surcharger cette méthode pour que l'owner soit défini automatiquement
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    """ def get_queryset(self):
        """
""" Cette méthode est surchargée pour retourner uniquement les notes
        appartenant à l'utilisateur actuellement authentifié.
        C'est la méthode standard pour implémenter le filtrage au niveau des listes.
        Surcharge le queryset pour appliquer une logique de visibilité basée sur les rôles.
        """ """
        # On récupère l'utilisateur qui fait la requête.
        user = self.request.user

        #if user.groups == 'Editeurs en chef':
            #return Article.objects.all()
        
        # On retourne un queryset qui ne contient que les notes de cet utilisateur.
        #return Article.objects.filter(author=user)

        # On vérifie si l'utilisateur est authentifié et s'il est un super-utilisateur
        # ou un membre du groupe "Éditeurs en Chef".
        if user.is_authenticated and (user.is_superuser or user.groups.filter(name='Éditeurs en Chef').exists()):
            # Si c'est le cas, il peut voir tous les articles.
            return Article.objects.all()

        # Pour tous les autres utilisateurs authentifiés, ils ne voient que leurs propres articles.
        # (Dans un vrai blog, on retournerait ici les articles publiés + les brouillons de l'utilisateur)
        if user.is_authenticated:
            return Article.objects.filter(author=user)

        # Pour les utilisateurs anonymes, ils ne voient rien dans cet exemple.
        # (Dans un vrai blog, on retournerait ici Article.objects.filter(status='published'))
        return Article.objects.none() """
    
@api_view(['GET'])
def Referrer_test(request):
    data = {
        "titre": "<h1>Page de Test pour Referrer-Policy</h1>",
        "paragraphe": "<p>Cliquez sur le lien ci-dessous pour voir l'en-tête Referer envoyé.</p>",
        "lien": '<a href="https://httpbin.org/get" target="_blank">Tester le Referer vers un site externe</a>', 
        "cliquez": 'https://httpbin.org/get'
        }
    return Response(data)

