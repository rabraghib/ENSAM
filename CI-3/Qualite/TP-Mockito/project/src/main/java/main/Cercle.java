package main;

public class Cercle implements IForme {
    private double rayon;

    public Cercle(double r) {
        rayon = r;
    }

    public double getRayon() {
        return rayon;
    }

    @Override
    public double aire() {
        return getRayon() * getRayon() * Math.PI;
    }
}
