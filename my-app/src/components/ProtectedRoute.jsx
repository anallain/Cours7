import React, { useContext } from "react";
import { Navigate, useLocation } from "react-router-dom";
import { AuthContext } from "../context/AuthContext";

const ProtectedRoute = ({ children }) => {
    const { isAuthenticated, isLoading } = useContext(AuthContext);

    // Le hook useLocation nous donne des informations sur l'URL actuelle.
    const location = useLocation();

    // 1. Attendre la fin de la vérification d'authentification
    if (isLoading) {
        return <div>Chargement...</div>; // Ou un spinner de chargement
    }

    // Si l'utilisateur n'est pas authentifié...
    if (!isAuthenticated) {
        // 1. On le redirige vers la page de connexion "/login".
        // 2. On sauvegarde l'URL qu'il tentait d'atteindre dans l'état "state" de la redirection.
        //    C'est crucial pour une bonne expérience utilisateur !
        return <Navigate to="/login" state={{ from: location }} replace />;
    }

    // Si tout est bon, on affiche le composant enfant (la page protégée).
    return children;
};

export default ProtectedRoute;
