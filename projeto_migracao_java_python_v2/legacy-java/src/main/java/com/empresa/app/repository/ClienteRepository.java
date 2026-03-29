package com.empresa.app.repository;

import com.empresa.app.model.Cliente;
import org.springframework.stereotype.Repository;

import java.util.*;
import java.util.concurrent.atomic.AtomicLong;

@Repository
public class ClienteRepository {
    private final Map<Long, Cliente> banco = new HashMap<>();
    private final AtomicLong sequence = new AtomicLong(1);

    public List<Cliente> findAll() {
        return new ArrayList<>(banco.values());
    }

    public Optional<Cliente> findById(Long id) {
        return Optional.ofNullable(banco.get(id));
    }

    public Cliente save(Cliente cliente) {
        if (cliente.getId() == null) {
            cliente.setId(sequence.getAndIncrement());
        }
        banco.put(cliente.getId(), cliente);
        return cliente;
    }
}
