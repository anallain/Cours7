import axios from "axios";

// Création d'une instance Axios personnalisée.
// Toutes les requêtes faites avec cette instance auront cette configuration de base.
const axiosInstance = axios.create({
    baseURL: `${import.meta.env.VITE_API_URL}/api`, // L'URL de base de notre API Django
    timeout: 5000, // La requête sera annulée si elle prend plus de 5 secondes
    headers: {
        "Content-Type": "application/json",
        Accept: "application/json",
    },
});

// ===================================================================
// =================== INTERCEPTEUR DE REQUETE =======================
// ===================================================================
// Cet intercepteur s'exécute AVANT chaque requête envoyée.
axiosInstance.interceptors.request.use(
    // Cette fonction est appelée si la configuration de la requête est valide.
    (config) => {
        // On récupère l'access token depuis le localStorage.
        // Dans une application réelle, cela pourrait venir d'un store (Redux) ou d'un cookie.
        const accessToken = localStorage.getItem("access_token");

        // S'il y a un token, on l'ajoute à l'en-tête 'Authorization'.
        if (accessToken) {
            config.headers["Authorization"] = `Bearer ${accessToken}`;
        }

        // --- DEBUT DE LA CORRECTION DE L'EXERCICE ---
        // Logique pour ajouter l'en-tête de langue
        const userLanguage = localStorage.getItem("user_language");
        if (userLanguage) {
            config.headers["Accept-Language"] = userLanguage;
        }
        // --- FIN DE LA CORRECTION DE L'EXERCICE ---

        // Il est crucial de retourner l'objet 'config' pour que la requête puisse continuer.
        return config;
    },
    // Cette fonction est appelée s'il y a une erreur dans la configuration de la requête.
    (error) => {
        // On laisse l'erreur se propager pour qu'elle puisse être traitée ailleurs.
        return Promise.reject(error);
    },
);

// ===================================================================
// =================== INTERCEPTEUR DE REPONSE =======================
// ===================================================================

let isRefreshing = false;
let failedQueue = [];

const processQueue = (error, token = null) => {
    failedQueue.forEach((prom) => {
        if (error) {
            prom.reject(error);
        } else {
            prom.resolve(token);
        }
    });
    failedQueue = [];
};

// Cet intercepteur s'exécute APRÈS avoir reçu une réponse.
axiosInstance.interceptors.response.use(
    (response) => response,
    async (error) => {
        const originalRequest = error.config;

        if (error.response.status === 401 && !originalRequest._retry) {
            if (isRefreshing) {
                return new Promise(function (resolve, reject) {
                    failedQueue.push({ resolve, reject });
                })
                    .then((token) => {
                        originalRequest.headers["Authorization"] =
                            "Bearer " + token;
                        return axiosInstance(originalRequest);
                    })
                    .catch((err) => {
                        return Promise.reject(err);
                    });
            }

            originalRequest._retry = true;
            isRefreshing = true;

            const refreshToken = localStorage.getItem("refresh_token");
            if (!refreshToken) {
                // Gérer la déconnexion
                return Promise.reject(error);
            }

            return new Promise(function (resolve, reject) {
                axios
                    .post("http://127.0.0.1:8000/api/token/refresh/", {
                        refresh: refreshToken,
                    })
                    .then((response) => {
                        const newAccessToken = response.data.access;
                        localStorage.setItem("access_token", newAccessToken);
                        axiosInstance.defaults.headers.common["Authorization"] =
                            "Bearer " + newAccessToken;
                        originalRequest.headers["Authorization"] =
                            "Bearer " + newAccessToken;
                        processQueue(null, newAccessToken);
                        resolve(axiosInstance(originalRequest));
                    })
                    .catch((err) => {
                        processQueue(err, null);
                        // Gérer la déconnexion
                        reject(err);
                    })
                    .finally(() => {
                        isRefreshing = false;
                    });
            });
        }

        return Promise.reject(error);
    },
);

// On exporte l'instance configurée pour l'utiliser dans toute l'application.
export default axiosInstance;
