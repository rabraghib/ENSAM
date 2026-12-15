package com.xproce.lab01.productservice;

public record ProductResponse(
        String productId,
        String name,
        String servedByInstance,
        int requestCountOnInstance
) {}
