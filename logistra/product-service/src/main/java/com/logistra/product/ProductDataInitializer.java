package com.logistra.product;

import com.logistra.product.entity.Brand;
import com.logistra.product.entity.Category;
import com.logistra.product.entity.Product;
import com.logistra.product.repository.BrandRepository;
import com.logistra.product.repository.CategoryRepository;
import com.logistra.product.repository.ProductRepository;
import org.springframework.boot.CommandLineRunner;
import org.springframework.stereotype.Component;

import java.math.BigDecimal;

@Component
public class ProductDataInitializer implements CommandLineRunner {

    private final ProductRepository productRepository;
    private final CategoryRepository categoryRepository;
    private final BrandRepository brandRepository;

    public ProductDataInitializer(ProductRepository productRepository,
                                  CategoryRepository categoryRepository,
                                  BrandRepository brandRepository) {
        this.productRepository = productRepository;
        this.categoryRepository = categoryRepository;
        this.brandRepository = brandRepository;
    }

    @Override
    public void run(String... args) throws Exception {
        if (productRepository.count() == 0) {
            Category electronics = new Category();
            electronics.setName("Electronics");
            electronics.setDescription("Industrial IoT and Sensors");
            electronics.setActive(true);
            electronics = categoryRepository.save(electronics);

            Brand logistraBrand = new Brand();
            logistraBrand.setName("LOGISTRA");
            logistraBrand.setActive(true);
            logistraBrand = brandRepository.save(logistraBrand);

            Product p1 = new Product();
            p1.setSku("LGT-1994");
            p1.setName("Premium IoT Sensor Widget");
            p1.setDescription("High-accuracy warehouse environment telemetry module");
            p1.setCategory(electronics);
            p1.setBrand(logistraBrand);
            p1.setUnit("PCS");
            p1.setPrice(new BigDecimal("149.99"));
            p1.setCost(new BigDecimal("89.50"));
            p1.setBarcode("8901234567890");
            p1.setReorderLevel(150);
            p1.setReorderQuantity(500);
            p1.setStatus(Product.ProductStatus.ACTIVE);
            productRepository.save(p1);

            Product p2 = new Product();
            p2.setSku("LGT-2026");
            p2.setName("Industrial Barcode Scanner Term");
            p2.setDescription("Rugged 2D imager with long-range Bluetooth");
            p2.setCategory(electronics);
            p2.setBrand(logistraBrand);
            p2.setUnit("PCS");
            p2.setPrice(new BigDecimal("499.00"));
            p2.setCost(new BigDecimal("320.00"));
            p2.setBarcode("8901234567891");
            p2.setReorderLevel(50);
            p2.setReorderQuantity(100);
            p2.setStatus(Product.ProductStatus.ACTIVE);
            productRepository.save(p2);

            System.out.println("Default products initialized successfully.");
        }
    }
}
