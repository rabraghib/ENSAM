package strategy;

public interface PayStrategy {
    void collectPaymentDetails();
    boolean pay(int amount);
}
