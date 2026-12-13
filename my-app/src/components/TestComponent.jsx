export default function TestComponent() {
    const handleCrash = () => {
        // Cette fonction va planter car 'undefined' n'a pas de propriété 'name'
        throw new Error("Erreur venant de TestComponent");
        const user = undefined;
        console.log(user.name);
    };

    return <button onClick={handleCrash}>Crash Test</button>;
}
