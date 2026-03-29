package com.empresa.app.controller;

import com.empresa.app.dto.ClienteRequest;
import com.empresa.app.model.Cliente;
import com.empresa.app.service.ClienteService;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/clientes")
public class ClienteController {
    private final ClienteService service;

    public ClienteController(ClienteService service) {
        this.service = service;
    }

    @GetMapping
    public List<Cliente> listarTodos() {
        return service.listarTodos();
    }

    @GetMapping("/{id}")
    public Cliente buscarPorId(@PathVariable Long id) {
        return service.buscarPorId(id);
    }

    @PostMapping
    public Cliente cadastrar(@RequestBody ClienteRequest request) {
        return service.cadastrar(request);
    }

    @GetMapping("/desconto")
    public double calcularDesconto(@RequestParam double valor, @RequestParam double percentual) {
        return service.calcularDesconto(valor, percentual);
    }
}
