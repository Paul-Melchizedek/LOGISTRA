package com.logistra.auth;

import com.logistra.auth.entity.Role;
import com.logistra.auth.entity.User;
import com.logistra.auth.repository.RoleRepository;
import com.logistra.auth.repository.UserRepository;
import org.springframework.boot.CommandLineRunner;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Component;
import org.springframework.transaction.annotation.Transactional;

import java.util.Set;

@Component
public class DataInitializer implements CommandLineRunner {

    private final RoleRepository roleRepository;
    private final UserRepository userRepository;
    private final PasswordEncoder passwordEncoder;

    public DataInitializer(RoleRepository roleRepository, UserRepository userRepository, PasswordEncoder passwordEncoder) {
        this.roleRepository = roleRepository;
        this.userRepository = userRepository;
        this.passwordEncoder = passwordEncoder;
    }

    @Override
    @Transactional
    public void run(String... args) throws Exception {
        // Initialize Roles
        for (Role.RoleType roleType : Role.RoleType.values()) {
            roleRepository.findByName(roleType).orElseGet(() -> {
                Role newRole = new Role();
                newRole.setName(roleType);
                return roleRepository.save(newRole);
            });
        }

        // Initialize Super Admin
        if (!userRepository.existsByEmail("admin@logistra.com")) {
            Role adminRole = roleRepository.findByName(Role.RoleType.SUPER_ADMIN).orElseThrow();
            
            User admin = User.builder()
                    .username("admin")
                    .email("admin@logistra.com")
                    .password(passwordEncoder.encode("admin123"))
                    .firstName("System")
                    .lastName("Administrator")
                    .active(true)
                    .roles(Set.of(adminRole))
                    .build();
            userRepository.save(admin);
            System.out.println("Default Super Admin created: admin@logistra.com / admin123");
        }
    }
}
