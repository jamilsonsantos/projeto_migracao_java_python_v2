package com.empresa.app.service;

import com.empresa.app.repository.ClienteRepository;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;

public class ClienteServiceTest {
    @Test
    void deveCalcularDesconto() {
        ClienteService service = new ClienteService(new ClienteRepository());
        assertEquals(90.0, service.calcularDesconto(100.0, 10.0));
    }
}
