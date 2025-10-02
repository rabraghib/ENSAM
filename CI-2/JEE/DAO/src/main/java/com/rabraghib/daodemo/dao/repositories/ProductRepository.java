package com.rabraghib.daodemo.dao.repositories;

import com.rabraghib.daodemo.dao.entities.Product;
import org.springframework.data.jpa.repository.JpaRepository;

public interface ProductRepository extends JpaRepository<Product, Long> {
}
