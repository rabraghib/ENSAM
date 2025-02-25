<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TP 02 - PHP Website</title>
</head>

<body>

    <form action="script.php" method="post">

        <p>Êtes-vous prêt à payer plus cher pour une voiture qui respecte l'environnement ?</p>
        <input type="radio" id="oui" name="envirment" value="oui">
        <label for="oui">Oui</label><br>
        <input type="radio" id="non" name="envirment" value="non">
        <label for="non">Non</label><br>

        <br>
        <button type="submit">Submit</button>
    </form>

</body>

</html>
