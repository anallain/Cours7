import React, { useContext, useEffect, useState } from "react";
import { AuthContext } from "../context/AuthContext";
import axios from "axios";

// Simule une liste d'utilisateurs venant de l'API
/* const users = [
    { id: 1, name: "Utilisateur Lambda" },
    { id: 2, name: "Autre Utilisateur" },
]; */

const UserListPage = () => {
    const { user } = useContext(AuthContext);
    const [users, setUsers] = useState([]);

    useEffect(() => {
        const fetchData = async () => {
            try {
                const response = await axios.get(
                    /* "https://localhost:8000/api/articles/", */
                    /* "https://127.0.0.1:8000/api/articles/", */
                    { baseURL: `${import.meta.env.VITE_API_URL}/api` },
                );
                setUsers(response.data);
            } catch (err) {
                console.error("--- ERROR FETCHING DATA ---");
                console.error("Error object:", err);
                if (err.message.includes("Network Error")) {
                    console.error(
                        "This might be a CORS issue or Django server down.",
                    );
                } else if (err.response) {
                    console.error("API Error Response:", err.response);
                } else {
                    console.error("Generic Error:", err.message);
                }
            }
        };
        fetchData();
    }, []);

    const handleDelete = async (userId) => {
        // Logique pour appeler l'API de suppression
        // IMPORTANT : Le backend DOIT vérifier si l'utilisateur a le droit de faire cette action !
        /* alert(
            `Tentative de suppression de l'utilisateur ${userId}. Le backend doit valider cette action.`,
        ); */
        try {
            // axios.get retourne une promesse qui résout avec l'objet réponse
            const response = await axios.delete(
                /* `https://127.0.0.1:8000/api/articles/${userId}/`, */
                { baseURL: `${import.meta.env.VITE_API_URL}/api` },
            );
        } catch (error) {}
    };

    return (
        <div>
            <h1>Liste des Utilisateurs</h1>
            <ul>
                {users.map((u) => (
                    <li key={u.id}>
                        {u.title}
                        {/* Le bouton n'est rendu que si l'utilisateur connecté est un admin */}
                        {user && user.role === "admin" && (
                            <button
                                onClick={() => handleDelete(u.id)}
                                style={{ marginLeft: "1rem" }}
                            >
                                Supprimer
                            </button>
                        )}
                    </li>
                ))}
            </ul>
        </div>
    );
};

export default UserListPage;
