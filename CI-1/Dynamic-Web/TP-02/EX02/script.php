<!DOCTYPE html>
<html lang="en">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>TP 02 - PHP Website</title>
</head>

<body>

  <?php

  if ($_POST['envirment'] == "oui") {
    echo "<p>Vous devriez acheter une voiture électrique</p>";
  } else {
    echo "<p>Vous devriez acheter une voiture à essence</p>";
  }

  ?>

</body>

</html>
