package com.rabraghib.daodemo;

import com.rabraghib.daodemo.dao.entities.Product;
import com.rabraghib.daodemo.dao.repositories.ProductRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.CommandLineRunner;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

import java.util.List;

@SpringBootApplication
public class DaodemoApplication implements CommandLineRunner {

    @Autowired
    private ProductRepository productRepository;


    public static void main(String[] args) {
        SpringApplication.run(DaodemoApplication.class, args);
    }

    @Override
    public void run(String... args) throws Exception {
        productRepository.saveAll(
            List.of(
                new Product(null, "Mac", "No comment", 99999.7),
                new Product(null, "Lenovo", "Nadiii", 999.7),
                new Product(null, "Kitab", "N/A", 59.7)
            )
        );

        List<Product> products = productRepository.findAll();

        for (Product product : products) {
        product.se
            System.out.println(product);
        }



        System.out.println("Deleting...");

        productRepository.deleteById(products.get(0).getId());


        products = productRepository.findAll();

        for (Product product : products) {
            System.out.println(product);
        }



    }
}
