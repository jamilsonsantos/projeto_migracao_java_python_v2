package com.empresa.app.service;

import com.empresa.app.dto.ClienteRequest;
import com.empresa.app.exception.BusinessException;
import com.empresa.app.model.Cliente;
import com.empresa.app.repository.ClienteRepository;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class ClienteService {
    private final ClienteRepository repository;

    public ClienteService(ClienteRepository repository) {
        this.repository = repository;
    }

    public List<Cliente> listarTodos() {
        return repository.findAll();
    }

    public Cliente buscarPorId(Long id) {
        return repository.findById(id)
                .orElseThrow(() -> new BusinessException("Cliente não encontrado"));
    }

    public Cliente cadastrar(ClienteRequest request) {
        validar(request);
        Cliente cliente = new Cliente(null, request.getNome(), request.getEmail(), request.getLimiteCredito());
        return repository.save(cliente);
    }

    public double calcularDesconto(double valor, double percentual) {
        if (percentual < 0 || percentual > 100) {
            throw new BusinessException("Percentual inválido");
        }
        return valor - (valor * percentual / 100.0);
    }

    private void validar(ClienteRequest request) {
        if (request.getNome() == null || request.getNome().isBlank()) {
            throw new BusinessException("Nome é obrigatório");
        }
        if (request.getEmail() == null || !request.getEmail().contains("@")) {
            throw new BusinessException("E-mail inválido");
        }
        if (request.getLimiteCredito() == null || request.getLimiteCredito() < 0) {
            throw new BusinessException("Limite de crédito inválido");
        }
    }
}
