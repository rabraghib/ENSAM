<?php

echo "Exercice 01: <br/>";
function mettrenMaj($tab)
{
    return array_map(function($s){
        $s= strtolower($s);
        $len=strlen($s);
        if ($len>2) {
            $s[0] = strtoupper($s[0]);
            $s[$len-2] = strtoupper($s[$len-2]);
        } else {
            $s = strtoupper($s);
        }
        return $s;
    }, $tab);

}
echo "<pre>";
print_r(mettrenMaj(["madrId","PaRis","casablanca"]));
echo "</pre>";

echo "<br/><br/>";
echo "Exercice 02: <br/>";
function traiterTexte($texte)
{
    $words = [];
    $currentWord = "";
    for ($i = 0; $i < strlen($texte); $i++) {
        if ($texte[$i] == " ") {
            if (strlen($currentWord) > 0) {
                $words[] = $currentWord;
            }
            $currentWord = "";
        } else {
            $currentWord .= $texte[$i];
        }
    }
    if (strlen($currentWord) > 0) {
        $words[] = $currentWord;
    }


    $longestWord = "";
    foreach ($words as $word) {
        if (strlen($word) > strlen($longestWord)) {
            $longestWord = $word;
        }
    }

    $wordsFreq = [];
    for ($i = 0; $i < count($words); $i++) {
        if(!array_key_exists($words[$i], $wordsFreq)){
            $wordsFreq[$words[$i]] = 0;
        }
        $wordsFreq[$words[$i]]++;
    }

    return [
        "nombre de mots" => str_word_count($texte),
        "mot plus long" => $longestWord,
        "occurences" => $wordsFreq
    ];
}
echo "<pre>";
print_r(traiterTexte("Ceci est un exemple de test"));
echo "</pre>";

echo "<br/><br/>";
echo "Exercice 03: <br/>";
function remplacerLettres($texte)
{
    for ($i = 0; $i < strlen($texte); $i++) {
        $texte[$i] =  match ($texte[$i]) {
            'e' => '3',
            'i' => '1',
            'o' => '0',
            default => $texte[$i],
        };
    }
    return $texte;
}
echo "<pre>";
print_r(remplacerLettres("Hello World"));
echo "</pre>";


echo "<br/><br/>";
echo "Exercice 04: <br/>";
function estMajure($birthdate)
{
    $dateNaissance = date_create($birthdate);
    $aujourdhui = date_create(date("d-m-Y"));
    $age = date_diff($dateNaissance, $aujourdhui);
    return  $age >= 18;
}
echo "<pre>";
print_r(estMajure("13-04-2004"));
echo "</pre>";
