/* import React, { useContext } from "react";
import { Navigate, useLocation } from "react-router-dom";
import { AuthContext } from "../context/AuthContext";

export default function AdminRoute() {
    const { user, isAuthenticated, isLoading } = useContext(AuthContext);

    // Si l'utilisateur n'est pas authentifié...
    if (!isAuthenticated) {
        // 1. On le redirige vers la page de connexion "/login".
        // 2. On sauvegarde l'URL qu'il tentait d'atteindre dans l'état "state" de la redirection.
        //    C'est crucial pour une bonne expérience utilisateur !
        return <Navigate to="/login" />;
    }

    if (user.role != "admin") {
        return <Navigate to="/login" />;
    }

    // Si tout est bon, on affiche le composant enfant (la page protégée).
    return children;
} */

import React, { useContext } from "react";
import { Navigate } from "react-router-dom";
import { AuthContext } from "../context/AuthContext";

const AdminRoute = ({ children }) => {
    const { isAuthenticated, user, isLoading } = useContext(AuthContext);

    if (isLoading) {
        return <div>Chargement...</div>;
    }

    // On vérifie les deux conditions : authentifié ET rôle admin
    if (!isAuthenticated || user?.role !== "admin") {
        // Redirige vers la page d'accueil si les conditions ne sont pas remplies
        return <Navigate to="/" replace />;
    }

    return children;
};

export default AdminRoute;
