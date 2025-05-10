<?php
session_start();

if (isset($_POST['start'])) {
  $_SESSION['score']          = 0;
  $_SESSION['question_index'] = 0;
  $_SESSION['answers']        = [];
}

$questions = [
  [
    'question' => 'Capitale de la France ?',
    'choices'  => ['Paris', 'Lyon', 'Marseille', 'Bordeaux'],
    'correct_i'  => 0
  ],
  [
    'question' => '7 = ?',
    'choices'  => ['5', '6', '7'],
    'correct_i'  => 2
  ],
  [
    'question' => 'Couleur du ciel ?',
    'choices'  => ['Rouge', 'Vert', 'Bleu', 'Jaune'],
    'correct_i'  => 2
  ]
];


if (isset($_POST['answer']) && $_SESSION['question_index'] < count($questions)) {
  $selected = intval($_POST['answer']);
  $current_index = $_SESSION['question_index'];
  if ($selected === $questions[$current_index]['correct_i']) {
    $_SESSION['score']++;
  }
  $_SESSION['answers'][] = $selected;
  $_SESSION['question_index']++;
}

if ($_SESSION['question_index'] >= count($questions)) {
  echo '<h1>Résultat</h1>';
  echo '<p>Score : ' . $_SESSION['score'] . ' / ' . count($questions) . '</p>';

  echo '<h2>Récapitulatif</h2>';
  for ($i = 0; $i < count($questions); $i++) {
    $q           = $questions[$i];
    $userAnswer  = $_SESSION['answers'][$i];
    $correct     = $q['correct_i'];

    echo '<p><strong>Question ' . ($i + 1) . '</strong> : ' . $q['question'] . '</p>';
    echo '<p>Votre réponse : ' . $q['choices'][$userAnswer] . '</p>';
    echo '<p>Bonne réponse : ' . $q['choices'][$correct] . '</p>';
    echo '<hr>';
  }
  echo '<a href="index.php">Recommencer le quiz</a>';

  exit;
}



$current_index   = $_SESSION['question_index'];
$current_question = $questions[$current_index];
?>
<!DOCTYPE html>
<html lang="en">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Quiz</title>
</head>

<body>
  <h1>Question <?php echo $current_index + 1; ?></h1>
  <p><?php echo $current_question['question']; ?></p>

  <form method="post">
    <?php foreach ($current_question['choices'] as $index => $choice): ?>
      <label>
        <input type="radio" name="answer" value="<?php echo $index; ?>" required>
        <?php echo htmlspecialchars($choice); ?>
      </label>
      <br>
    <?php endforeach; ?>
    <br>
    <button type="submit">Valider</button>
  </form>
</body>

</html>
