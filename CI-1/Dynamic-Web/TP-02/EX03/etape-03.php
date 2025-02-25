<?php

$nom = $_POST['nom'];
$prenom = $_POST['prenom'];
$age = $_POST['age'];
$email = $_POST['email'];
$phone = $_POST['phone'];


$error = "";
if (empty($nom)) {
  $error = "Nom est vide";
} else if (empty($prenom)) {
  $error = "Prénom est vide";
} else if (empty($age)) {
  $error = "Age est vide";
} else if (!is_numeric($age)) {
  $error = "Age doit être un nombre";
} else if (empty($email)) {
  $error = "Email est vide";
} else if (empty($phone)) {
  $error = "Phone est vide";
}

?>


<!DOCTYPE html>
<html lang="en">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>TP 02 Ex 03 (Etape 3/3)</title>
</head>

<body>

  <?php
  if ($error != "") {
    echo '<div style="color:red;">' . $error . '</div>';
  } else {
    echo '<form action="etape-02.php" method="post">';
    echo '<input type="text" name="nom" value="' . $nom . '" hidden>';
    echo '<input type="text" name="prenom" value="' . $prenom . '" hidden>';
    echo '<input type="text" name="age" value="' . $age . '" hidden>';
    echo <<<XML
          <p>Votre demande a été bien enregistrée</p>
          <br>
          <p>Nom: $nom</p>
          <p>Prénom: $prenom</p>
          <p>Age: $age</p>
          <p>Email: $email</p>
          <p>Phone: $phone</p>
          <br>
          <button type="submit">Revenir à l'étape 2</button>
      XML;
    echo '</form>';
  }
  ?>

</body>

</html>
