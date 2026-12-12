export default function LoginPage() {
    return (
        <div>
            <h1>Page de Test pour Referrer-Policy</h1>
            <p>
                Cliquez sur le lien ci-dessous pour voir l'en-tête Referer
                envoyé.
            </p>
            <a href="https://httpbin.org/get" target="_blank">
                Tester le Referer vers un site externe
            </a>
        </div>
    );
}
