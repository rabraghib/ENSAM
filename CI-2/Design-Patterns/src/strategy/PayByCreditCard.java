package strategy;

public class PayByCreditCard implements PayStrategy {
    @Override
    public void collectPaymentDetails() {
        System.out.println("Collect CreditCard Details");
    }

    @Override
    public boolean pay(int amount) {
        System.out.println("Pay by CreditCard");
        return false;
    }
}
