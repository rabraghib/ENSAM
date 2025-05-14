<?php

class Rectangle
{
    private int $longueur;
    private int $largeur;

    public function __construct($longueur, $largeur)
    {
        $this->longueur = $longueur;
        $this->largeur = $largeur;
    }

    public function getLongueur()
    {
        return $this->longueur;
    }

    public function getLargeur()
    {
        return $this->largeur;
    }

    public function setLongueur($longueur)
    {
        $this->longueur = $longueur;
    }

    public function setLargeur($largeur)
    {
        $this->largeur = $largeur;
    }

    public function getAire()
    {
        return $this->largeur * $this->longueur;
    }

    public function getPerimetre()
    {
        return 2 * ($this->largeur + $this->longueur);
    }

    public function afficher()
    {
        echo "Longueur: " . $this->longueur . "<br>";
        echo "Largeur: " . $this->largeur . "<br>";
        echo "Aire: " . $this->getAire() . "<br>";
        echo "Perimetre: " . $this->getPerimetre() . "<br>";
    }
}

echo "<b>Rectangle 1:</b><br>";
$rectangle = new Rectangle(25, 10);
$rectangle->afficher();

echo "<br>";
echo "<b>Rectangle 2:</b><br>";
$rectangle2 = new Rectangle(7, 13);
$rectangle2->afficher();

echo "<br>";
echo "<b>Rectangle 3:</b><br>";
$rectangle3 = new Rectangle(33, 99);
$rectangle3->afficher();
