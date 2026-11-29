package com.logistra.auth.controller;

import com.logistra.auth.dto.AuthDtos;
import com.logistra.auth.entity.Role;
import com.logistra.auth.entity.User;
import com.logistra.auth.repository.RoleRepository;
import com.logistra.auth.repository.UserRepository;
import com.logistra.auth.security.JwtService;
import com.logistra.auth.security.UserDetailsImpl;
import org.springframework.http.ResponseEntity;
import org.springframework.security.authentication.AuthenticationManager;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Optional;
import java.util.Set;
import java.util.stream.Collectors;

@RestController
@RequestMapping("/api/auth")
public class AuthController {

    private final AuthenticationManager authenticationManager;
    private final UserRepository userRepository;
    private final RoleRepository roleRepository;
    private final PasswordEncoder passwordEncoder;
    private final JwtService jwtService;

    public AuthController(AuthenticationManager authenticationManager, UserRepository userRepository,
                          RoleRepository roleRepository, PasswordEncoder passwordEncoder, JwtService jwtService) {
        this.authenticationManager = authenticationManager;
        this.userRepository = userRepository;
        this.roleRepository = roleRepository;
        this.passwordEncoder = passwordEncoder;
        this.jwtService = jwtService;
    }

    @PostMapping("/login")
    public ResponseEntity<?> authenticateUser(@RequestBody AuthDtos.LoginRequest loginRequest) {
        String identifier = loginRequest.getIdentifier();
        if (identifier == null || identifier.trim().isEmpty()) {
            return ResponseEntity.badRequest().body("Error: Email or username must be provided!");
        }

        try {
            Authentication authentication = authenticationManager.authenticate(
                    new UsernamePasswordAuthenticationToken(identifier, loginRequest.getPassword()));

            SecurityContextHolder.getContext().setAuthentication(authentication);
            UserDetailsImpl userDetails = (UserDetailsImpl) authentication.getPrincipal();
            User user = userDetails.getUser();
            
            String jwt = jwtService.generateToken(user);
            
            List<String> roles = userDetails.getAuthorities().stream()
                    .map(item -> item.getAuthority())
                    .collect(Collectors.toList());

            AuthDtos.AuthResponse responseObj = new AuthDtos.AuthResponse(
                    jwt,
                    user.getId(),
                    user.getUsername(),
                    user.getEmail(),
                    roles
            );

            return ResponseEntity.ok().body(responseObj);
        } catch (org.springframework.security.core.AuthenticationException e) {
            return ResponseEntity.status(401).body("Error: Invalid credentials (" + e.getMessage() + ")");
        }
    }

    @PostMapping("/register")
    public ResponseEntity<?> registerUser(@RequestBody AuthDtos.RegisterRequest signUpRequest) {
        try {
            if (signUpRequest.getEmail() == null || signUpRequest.getEmail().trim().isEmpty()) {
                return ResponseEntity.badRequest().body("Error: Email is required!");
            }
            if (signUpRequest.getUsername() == null || signUpRequest.getUsername().trim().isEmpty()) {
                return ResponseEntity.badRequest().body("Error: Username is required!");
            }
            if (signUpRequest.getPassword() == null || signUpRequest.getPassword().trim().isEmpty()) {
                return ResponseEntity.badRequest().body("Error: Password is required!");
            }

            if (userRepository.existsByEmail(signUpRequest.getEmail())) {
                return ResponseEntity.badRequest().body("Error: Email is already in use!");
            }

            if (userRepository.existsByUsername(signUpRequest.getUsername())) {
                return ResponseEntity.badRequest().body("Error: Username is already taken!");
            }

            Role userRole = null;
            if (signUpRequest.getRole() != null && !signUpRequest.getRole().trim().isEmpty()) {
                try {
                    Role.RoleType rt = Role.RoleType.valueOf(signUpRequest.getRole().toUpperCase());
                    Optional<Role> roleOpt = roleRepository.findByName(rt);
                    if (roleOpt.isPresent()) {
                        userRole = roleOpt.get();
                    } else {
                        Role newRole = new Role(rt);
                        userRole = roleRepository.save(newRole);
                    }
                } catch (IllegalArgumentException e) {
                    return ResponseEntity.badRequest().body("Error: Invalid role provided!");
                }
            } else {
                Optional<Role> roleOpt = roleRepository.findByName(Role.RoleType.VIEWER);
                if (roleOpt.isPresent()) {
                    userRole = roleOpt.get();
                } else {
                    Role newRole = new Role(Role.RoleType.VIEWER);
                    userRole = roleRepository.save(newRole);
                }
            }

            User user = new User();
            user.setUsername(signUpRequest.getUsername());
            user.setEmail(signUpRequest.getEmail());
            user.setPassword(passwordEncoder.encode(signUpRequest.getPassword()));
            user.setFirstName(signUpRequest.getFirstName());
            user.setLastName(signUpRequest.getLastName());
            user.setActive(true);
            user.setRoles(Set.of(userRole));

            userRepository.save(user);

            return ResponseEntity.ok("User registered successfully!");
        } catch (Exception e) {
            e.printStackTrace();
            return ResponseEntity.status(500).body("Error registering user: " + e.getMessage());
        }
    }
    
    @GetMapping("/public-key")
    public ResponseEntity<String> getPublicKey() {
        return ResponseEntity.ok(jwtService.getPublicKeyBase64());
    }
}
