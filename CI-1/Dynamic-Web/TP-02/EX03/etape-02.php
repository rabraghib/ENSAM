<?php

$nom = $_POST['nom'];
$prenom = $_POST['prenom'];
$age = $_POST['age'];

$error = "";
if (empty($nom)) {
  $error = "Nom est vide";
} else if (empty($prenom)) {
  $error = "Prénom est vide";
} else if (empty($age)) {
  $error = "Age est vide";
} else if (!is_numeric($age)) {
  $error = "Age doit être un nombre";
}

?>


<!DOCTYPE html>
<html lang="en">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>TP 02 Ex 03 (Etape 2/3)</title>
</head>

<body>

  <?php
  if ($error != "") {
    echo '<div style="color:red;">' . $error . '</div>';
  } else {
    echo '<form action="etape-03.php" method="post">';
    echo '<input type="text" name="nom" value="' . $nom . '" hidden>';
    echo '<input type="text" name="prenom" value="' . $prenom . '" hidden>';
    echo '<input type="text" name="age" value="' . $age . '" hidden>';
    echo <<<XML
          <label for="email">Email:</label><br>
          <input type="text" name="email"><br>

          <label for="phone">Phone Number:</label><br>
          <input type="text" name="phone"><br>
          <br>
          <button type="submit">Etape Suivant</button>
      XML;
    echo '</form>';
  }
  ?>

</body>

</html>
