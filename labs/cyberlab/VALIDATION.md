# Implementações e validações

[Voltar ao projeto](README.md)

Checkpoint: 31/12/2026.

## Virtualização

| Verificação | Resultado |
| --- | --- |
| Instalação do Proxmox VE | Concluída |
| Atualização do hypervisor | Concluída |
| Módulos KVM | Carregados |
| Disponibilidade de /dev/kvm | Confirmada |
| Serviços com falha após atualização | Nenhum registrado |
| Bridges internas | Criadas |

## Firewall e gerenciamento

| Verificação | Resultado |
| --- | --- |
| Interface administrativa do Proxmox | Funcionando |
| Acesso SSH administrativo autorizado | Funcionando |
| Console noVNC | Funcionando |
| Interface administrativa do pfSense | Funcionando |
| Restrições de acesso administrativo | Validadas nos cenários registrados |

## Testes de rede

Os testes abaixo foram realizados utilizando o Debian
VM900 no segmento de gerenciamento.

| Teste | Resultado observado |
| --- | --- |
| Resolução DNS local | Aprovado |
| DNSSEC com domínio válido | Aprovado |
| DNSSEC com domínio inválido | Rejeitado conforme esperado |
| DNS externo direto via UDP/TCP | Bloqueado conforme esperado |
| HTTP autorizado | Aprovado |
| HTTPS com validação TLS | Aprovado |
| Acesso administrativo não autorizado | Bloqueado |
| Acesso IPv6 link-local ao hypervisor | Bloqueado nos testes realizados |

Esses resultados comprovam os cenários testados no MGMT,
não a totalidade da matriz de isolamento.

## Administração Linux

- Instalação do Debian 13.8.
- Configuração de conectividade e resolução DNS.
- Configuração de acesso SSH.
- Diagnóstico de sincronização de horário.
- Ajuste do Chrony para utilização do serviço NTP local.

## Clonagem e identidade

A VM901 foi criada por clonagem completa da VM900.

Foram individualizados os identificadores da máquina,
o hostname, as chaves SSH e os arquivos de identidade DHCP.

A validação após reinicialização permanece pendente.

A interface virtual da VM901 permanece desconectada
durante essa etapa.

## Recuperação e backups

Existe uma exportação de configuração do pfSense
anterior ao hardening.

A estratégia de backup prevista contempla:

- Backups locais automatizados com VZDump.
- Compressão Zstandard.
- Política de retenção local.
- Cópia externa criptografada.
- Verificação de integridade.
- Restauração com identificador independente.
- Testes de recuperação com rede desconectada.

A solução de armazenamento externo permanece em avaliação.

Os procedimentos automatizados de backup e restauração
ainda não foram validados.

## Próximos critérios de aceitação

| Critério | Estado |
| --- | --- |
| Persistência da identidade da VM901 | Pendente |
| Reconexão controlada ao ENDPOINTS | Pendente |
| Matriz dos 20 pares intersegmentos | Pendente |
| Validação completa de NAT e isolamento | Pendente |
| Backup automatizado | Pendente |
| Restauração comprovada | Pendente |
| Medição de RPO e RTO | Pendente |
| Integração VPN | Pendente |
| Isolamento do ambiente MALWARE | Pendente |
