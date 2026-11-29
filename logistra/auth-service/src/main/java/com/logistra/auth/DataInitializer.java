package com.logistra.auth;

import com.logistra.auth.entity.Role;
import com.logistra.auth.entity.User;
import com.logistra.auth.repository.RoleRepository;
import com.logistra.auth.repository.UserRepository;
import org.springframework.boot.CommandLineRunner;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Component;
import org.springframework.transaction.annotation.Transactional;

import java.util.Optional;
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
            Optional<Role> roleOpt = roleRepository.findByName(roleType);
            if (!roleOpt.isPresent()) {
                Role newRole = new Role(roleType);
                roleRepository.save(newRole);
            }
        }

        // Initialize Super Admin
        if (!userRepository.existsByEmail("admin@logistra.com")) {
            Role adminRole = roleRepository.findByName(Role.RoleType.SUPER_ADMIN).orElseThrow();
            
            User admin = new User();
            admin.setUsername("admin");
            admin.setEmail("admin@logistra.com");
            admin.setPassword(passwordEncoder.encode("admin123"));
            admin.setFirstName("System");
            admin.setLastName("Administrator");
            admin.setActive(true);
            admin.setRoles(Set.of(adminRole));

            userRepository.save(admin);
            System.out.println("Default Super Admin created: admin@logistra.com / admin123");
        }
    }
}
