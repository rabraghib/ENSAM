<?php
$db = new PDO('mysql:host=localhost;dbname=University;charset=utf8', 'root', '');


$current = null;
if (isset($_POST['show-update'])) {
  $sql = "SELECT * FROM Etudiant WHERE CNE = :cne";
  $stmt = $db->prepare($sql);
  $stmt->execute([':cne' => $_POST['CNE']]);
  $current = $stmt->fetch(PDO::FETCH_ASSOC);
}

if (isset($_POST['add'])) {
  $sql = "INSERT INTO
    Etudiant (CNE, Nom, Prenom, Age, DateInscription, Adresse, Sexe, Moyenne)
    VALUES (:cne, :nom, :prenom, :age, :dateInscription, :adresse, :sexe, :moyenne)";
  $stmt = $db->prepare($sql);
  $stmt->execute([
    ':cne' => $_POST['CNE'],
    ':nom' => $_POST['Nom'],
    ':prenom' => $_POST['Prenom'],
    ':age' => $_POST['Age'],
    ':dateInscription' => $_POST['DateInscription'],
    ':adresse' => $_POST['Adresse'],
    ':sexe' => $_POST['Sexe'],
    ':moyenne' => $_POST['Moyenne'],
  ]);
}

if (isset($_POST['update'])) {
  $sql = "UPDATE Etudiant
    SET Nom = :nom, Prenom = :prenom, Age = :age, DateInscription = :dateInscription,
        Adresse = :adresse, Sexe = :sexe, Moyenne = :moyenne
    WHERE CNE = :cne";
  $stmt = $db->prepare($sql);
  $stmt->execute([
    ':cne' => $_POST['CNE'],
    ':nom' => $_POST['Nom'],
    ':prenom' => $_POST['Prenom'],
    ':age' => $_POST['Age'],
    ':dateInscription' => $_POST['DateInscription'],
    ':adresse' => $_POST['Adresse'],
    ':sexe' => $_POST['Sexe'],
    ':moyenne' => $_POST['Moyenne'],
  ]);
}

if (isset($_POST['delete'])) {
  $sql = "DELETE FROM Etudiant WHERE CNE = :cne";
  $stmt = $db->prepare($sql);
  $stmt->execute([':cne' => $_POST['CNE']]);
}

$stmt = $db->query("SELECT * FROM Etudiant");
$students = $stmt->fetchAll(PDO::FETCH_ASSOC);

?>

<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>University DB | Atelier PHP</title>
  </head>
  <body>
    <h3>Ajouter un étudiant</h3>
    <form method="post">
      <label>CNE: <input type="number" name="CNE" required></label><br>
      <label>Nom: <input name="Nom" maxlength="25"></label><br>
      <label>Prénom: <input name="Prenom" maxlength="25"></label><br>
      <label>Âge: <input type="number" name="Age"></label><br>
      <label>
        Date d'inscription:
        <input type="datetime-local" name="DateInscription">
      </label><br>
      <label>Adresse: <input name="Adresse"></label><br>
      <label>Sexe:
        <select name="Sexe">
          <option value="M">Masculin</option>
          <option value="F">Féminin</option>
        </select>
      </label><br>
      <label>Moyenne: <input type="number" name="Moyenne"></label><br><br>
      <button type="submit" name="add">Ajouter</button>
    </form>

    <?php if ($current): ?>
      <h3>Modifier l'étudiant - CNE <?= $current['CNE'] ?></h3>
      <form method="post">
        <input type="hidden" name="CNE" value="<?= $current['CNE'] ?>" required>
        <label>
          Nom:
          <input name="Nom" value="<?= $current['Nom'] ?>" maxlength="25">
        </label><br>
        <label>
          Prénom:
          <input name="Prenom" value="<?= $current['Prenom'] ?>" maxlength="25">
        </label><br>
        <label>
          Âge:
          <input type="number" name="Age" value="<?= $current['Age'] ?>">
        </label><br>
        <label>
          Date d'inscription:
          <input type="datetime-local" name="DateInscription"
            value="<?= $current['DateInscription'] ?>">
        </label><br>
        <label>
          Adresse:
          <input name="Adresse" value="<?= $current['Adresse'] ?>">
        </label><br>
        <label>Sexe:
          <select name="Sexe">
            <option value="M" <?= $current['Sexe']=='M' ? 'selected' : '' ?>>Masculin</option>
            <option value="F" <?= $current['Sexe']=='F' ? 'selected' : '' ?>>Féminin</option>
          </select>
        </label><br>
        <label>
          Moyenne:
          <input type="number" name="Moyenne" value="<?= $current['Moyenne'] ?>">
        </label><br><br>
        <button type="submit" name="update">Modifier</button>
      </form>
    <?php endif; ?>
    <br />
    <br />
    <h3>Liste des étudiants</h3>
    <ul>
      <?php foreach ($students as $s): ?>
        <li>
          CNE: <?= $s["CNE"] ?>,
          Nom: <?= $s["Nom"] ?>,
          Prénom: <?= $s["Prenom"] ?>,
          Âge: <?= $s["Age"] ?>,
          Date d'inscription: <?= $s["DateInscription"] ?>,
          Adresse: <?= $s["Adresse"] ?>,
          Sexe: <?= $s["Sexe"] ?>,
          Moyenne: <?= $s["Moyenne"] ?>,
          <form method="post">
            <input type="hidden" name="CNE" value="<?= $s["CNE"] ?>" required>
            <button type="submit" name="delete">Supprimer</button>
          </form>
          <form method="post">
            <input type="hidden" name="CNE" value="<?= $s["CNE"] ?>" required>
            <button type="submit" name="show-update">Modifier</button>
          </form>
        </li>
      <?php endforeach; ?>
    </ul>
  </body>
</html>
