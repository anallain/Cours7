# Bloc serveur pour l'API Django
# Accessible via https://api.monprojet.fr
server {
  listen 443 ssl http2;
  server_name api.monprojet.fr;

  # Configuration SSL (chemins à adapter, gérés par Certbot)
  ssl_certificate /etc/letsencrypt/live/api.monprojet.fr/fullchain.pem;
  ssl_certificate_key /etc/letsencrypt/live/api.monprojet.fr/privkey.pem;

  # Configuration SSL durcie
  ssl_protocols TLSv1.2 TLSv1.3;
  ssl_prefer_server_ciphers on;
  ssl_ciphers 'ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA-AES256-GCM-SHA384';

  # Le 'location' de base qui attrape toutes les requêtes pour ce domaine
  location / {
      # Transmet la requête au serveur d'application Gunicorn qui tourne en local sur le port 8000
      proxy_pass http://127.0.0.1:8000;

      # En-têtes essentiels pour que l'application Django ait le contexte correct
      proxy_set_header Host $host;
      proxy_set_header X-Real-IP $remote_addr;
      proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
      proxy_set_header X-Forwarded-Proto $scheme;
  }

  # Optionnel : un 'location' spécifique pour servir les fichiers statiques de l'admin Django
  location /static/ {
      alias /home/user/monprojet/staticfiles/;
  }
}

# Bloc serveur pour le frontend React
# Accessible via https://app.monprojet.fr
server {
  listen 443 ssl http2;
  server_name app.monprojet.fr;

  # La configuration SSL est identique à celle de l'API, mais avec ses propres fichiers de certificat
  ssl_certificate /etc/letsencrypt/live/app.monprojet.fr/fullchain.pem;
  ssl_certificate_key /etc/letsencrypt/live/app.monprojet.fr/privkey.pem;
  ssl_protocols TLSv1.2 TLSv1.3;
  ssl_prefer_server_ciphers on;
  ssl_ciphers 'ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA-AES256-GCM-SHA384';

  # Définit le répertoire racine où se trouve le build de l'application React
  root /var/www/app.monprojet.fr/build;

  # Le fichier à servir par défaut est l'index.html
  index index.html;

  # Cette section est cruciale pour les applications Single Page (SPA) comme React.
  # Elle s'assure que toute requête qui ne correspond pas à un fichier existant
  # (par exemple, /profil ou /parametres) est redirigée vers index.html,
  # laissant le routeur de React gérer l'affichage de la bonne page.
  location / {
      try_files $uri /index.html;
  }
}