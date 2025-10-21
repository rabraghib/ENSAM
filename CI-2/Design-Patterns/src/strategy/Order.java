package strategy;

public class Order {
    private int totalOrder;
    private boolean isClosed;

    public Order(int totalOrder, boolean isClosed) {
        this.totalOrder = totalOrder;
        this.isClosed = isClosed;
    }

    boolean process(PayStrategy strategy) {
        if (isClosed) {
            System.out.println("Order is closed");
            return false;
        }
        strategy.collectPaymentDetails();
        return strategy.pay(totalOrder);
    }


    public boolean isClosed() {
        return isClosed;
    }

    public void setClosed(boolean closed) {
        isClosed = closed;
    }


    public int getTotalOrder() {
        return totalOrder;
    }

    public void setTotalOrder(int totalOrder) {
        this.totalOrder = totalOrder;
    }
}
