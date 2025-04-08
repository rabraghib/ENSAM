<?php

// Qst 1
if (!file_exists('log.txt')) {
  file_put_contents('log.txt', '');
}

// Qst 2
file_put_contents('log.txt', date('Y-m-d H:i:s') . " - Hello\n");

// Qst 3
echo "logs.txt content: <br />";
echo "<pre>" . file_get_contents('log.txt') . "</pre>";


// Qst 4
echo "Ajouter une entree...";
file_put_contents('log.txt', date('Y-m-d H:i:s') . " - Hello 2\n", FILE_APPEND);

echo "logs.txt content: <br />";
echo "<pre>" . file_get_contents('log.txt') . "</pre>";


// Qst 5
echo "Supprimer le contenu...";
file_put_contents('log.txt', '');

echo "logs.txt content: <br />";
echo "<pre>" . file_get_contents('log.txt') . "</pre>";
