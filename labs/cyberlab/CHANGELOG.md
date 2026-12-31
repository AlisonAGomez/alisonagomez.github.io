# Histórico do CyberLab

[Voltar ao projeto](README.md)

## 2026-12-31 — Implantação inicial

### Infraestrutura

- Instalação e atualização do Proxmox VE.
- Configuração da virtualização aninhada.
- Criação de cinco bridges internas.
- Implantação do pfSense.
- Configuração de DHCP, DNSSEC, NTP, NAT e firewall.

### Segurança

- Hardening do acesso administrativo.
- Validação de cenários de bloqueio IPv4 e IPv6.
- Testes de resolução DNS e comunicação HTTP/HTTPS.

### Sistemas

- Instalação do Debian 13.8.
- Configuração de SSH e sincronização de horário.
- Clonagem completa da máquina de testes.
- Individualização da identidade da máquina clonada.

### Pendências

- Validação pós-reinicialização da VM clonada.
- Matriz completa de comunicação entre segmentos.
- Backup automatizado e restauração.
- Implantação do ambiente corporativo.
- Integração entre os dois hosts.

### Documentação

- Definição da arquitetura pública do CyberLab.
- Organização do inventário de infraestrutura.
- Registro das validações realizadas.
- Roadmap de 19 fases.
- Estrutura para futuras imagens e evidências.
