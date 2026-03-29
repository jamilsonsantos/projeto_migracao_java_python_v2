# Estratégia de Branches

## Branches principais
- `main`: versão estável
- `develop`: integração do time
- `feature/migracao-clientes`: migração do módulo de clientes
- `feature/migracao-pedidos`: migração do módulo de pedidos
- `hotfix/*`: correções urgentes

## Fluxo recomendado
1. Atualizar `develop`
2. Criar branch `feature/...`
3. Fazer commits pequenos
4. Publicar branch no GitHub
5. Abrir Pull Request para `develop`
6. Após validação, integrar em `main`
