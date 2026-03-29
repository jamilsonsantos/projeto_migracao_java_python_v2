package com.empresa.app.model;

public class Cliente {
    private Long id;
    private String nome;
    private String email;
    private Double limiteCredito;

    public Cliente() {}

    public Cliente(Long id, String nome, String email, Double limiteCredito) {
        this.id = id;
        this.nome = nome;
        this.email = email;
        this.limiteCredito = limiteCredito;
    }

    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }
    public String getNome() { return nome; }
    public void setNome(String nome) { this.nome = nome; }
    public String getEmail() { return email; }
    public void setEmail(String email) { this.email = email; }
    public Double getLimiteCredito() { return limiteCredito; }
    public void setLimiteCredito(Double limiteCredito) { this.limiteCredito = limiteCredito; }
}
