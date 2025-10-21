package strategy;

public class Demo {
    public static void main(String[] args) {
        Order order = new Order(100, false);
        PayStrategy payByCreditCard = new PayByCreditCard();
        PayStrategy payByPayPal = new PayByPayPal();

        order.process(payByCreditCard);
        order.process(payByPayPal);

        order.setClosed(true);

        order.process(payByPayPal);

    }
}
