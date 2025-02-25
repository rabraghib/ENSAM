<!DOCTYPE html>
<html lang="en">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>TP 02 - PHP Website</title>
</head>

<body>

  <?php

  $age = $_POST['age'];
  if (!is_numeric($age)) {
    echo "<p>Age non valid</p>";
  } else {
    echo "<p>Tu sera " . ($age + 1) . " dans votre prochain anniversaire</p>";
  }

  ?>

</body>

</html>
