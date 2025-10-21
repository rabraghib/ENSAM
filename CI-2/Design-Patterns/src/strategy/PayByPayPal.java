package strategy;

public class PayByPayPal implements PayStrategy {
    @Override
    public void collectPaymentDetails() {
        System.out.println("Collect PayPal Details");
    }

    @Override
    public boolean pay(int amount) {
        System.out.println("Pay by PayPal");
        return false;
    }
}
