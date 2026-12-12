import React, { createContext, useState, useEffect } from "react";

// 1. Créer le contexte
export const AuthContext = createContext(null);

// 2. Créer le fournisseur (Provider)
export const AuthProvider = ({ children }) => {
    /* const [user, setUser] = useState(null); // Pourrait contenir { token, username, role }
    const [isAuthenticated, setIsAuthenticated] = useState(false);
    const [isLoading, setIsLoading] = useState(true); */
    const [user, setUser] = useState({
        id: 20,
        username: "bidule",
        role: "admin",
    }); // Pourrait contenir { token, username, role }
    const [isAuthenticated, setIsAuthenticated] = useState(true);
    const [isLoading, setIsLoading] = useState(false);

    /* useEffect(() => {
        // Simule la vérification du token au chargement de l'app
        const token = localStorage.getItem("authToken");
        if (token) {
            // Dans une vraie app, on vérifierait la validité du token auprès du backend
            // Pour ce cours, on suppose que si le token existe, l'user est connecté.
            // On pourrait aussi décoder le JWT pour récupérer des infos (rôle, etc.)
            const userData = JSON.parse(localStorage.getItem("userData")); // Supposons que les infos user sont aussi stockées
            setUser(userData);
            setIsAuthenticated(true);
        }
        setIsLoading(false); // Fin de la vérification
    }, []); */

    const login = (userData, token) => {
        localStorage.setItem("authToken", token);
        localStorage.setItem("userData", JSON.stringify(userData));
        setUser(userData);
        setIsAuthenticated(true);
    };

    const logout = () => {
        localStorage.removeItem("authToken");
        localStorage.removeItem("userData");
        setUser(null);
        setIsAuthenticated(false);
    };

    // On expose l'état et les fonctions au reste de l'app
    return (
        <AuthContext.Provider
            value={{ user, isAuthenticated, isLoading, login, logout }}
        >
            {children}
        </AuthContext.Provider>
    );
};
