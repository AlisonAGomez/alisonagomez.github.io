# Inventário de infraestrutura

[Voltar ao projeto](README.md)

Referência: 31/12/2026.

## Hardware

| Recurso | Desktop | Notebook Lenovo LOQ |
| --- | --- | --- |
| CPU | Intel Core i5-2400 | Intel Core i5-12450H |
| Núcleos / threads | 4 / 4 | 8 / 12 |
| Memória | 16 GB | 16 GB DDR5 |
| Armazenamento | SSD 240 GB + HDD 1 TB | 2 NVMe de 512 GB |
| GPU | Não dimensionada para o projeto | RTX 2050 4 GB |
| Virtualização | VMware + Proxmox VE | VMware Workstation |
| Função | Infraestrutura | Operações de segurança |

## Máquinas implantadas no desktop

| Ambiente | Rede | vCPU | RAM | Disco | Estado |
| --- | --- | --- | --- | --- | --- |
| Proxmox VE | WAN/MGMT | 4 | 8 GiB | 300 GiB | Implantado |
| pfSense | Gateway | 1 | 1048 MiB | 10 GiB | Ativo |
| Debian VM900 | MGMT | 1 | 1024 MiB | 8 GiB | Testado; desligado |
| Debian VM901 | ENDPOINTS | 1 | 512 MiB | 8 GiB | Em configuração; NIC desconectada |

A memória das VMs internas está contida na memória
atribuída ao Proxmox VE.

## Cargas previstas no desktop

| Ambiente | Rede | vCPU | RAM | Disco |
| --- | --- | --- | --- | --- |
| Samba AD | AD | 1 | 1 GiB | 10 GiB |
| Windows 11 | ENDPOINTS | 2 | 4 GiB | 64 GiB |
| Metasploitable 2 | LAB-VUL | 1 | 512 MiB | 10 GiB |
| DVWA | LAB-VUL | 1 | 512 MiB | 8 GiB |
| Juice Shop | LAB-VUL | 1 | 1 GiB | 10 GiB |
| Debian serviços | A definir | 1 | 512 MiB | 8 GiB |
| Gateway VPN alternativo | A definir | 1 | 512 MiB | 5 GiB |
| Nginx | DMZ | 1 | 512 MiB | 5 GiB |

Os valores representam dimensionamento inicial, sujeito a
medições de desempenho e requisitos de cada aplicação.

Para cargas vulneráveis, será priorizado o uso de VMs com
kernel independente. Samba AD poderá utilizar VM ou LXC,
conforme os resultados de compatibilidade e isolamento.

## Cargas no notebook

| Ambiente | Rede prevista | vCPU | RAM | Disco | Estado |
| --- | --- | --- | --- | --- | --- |
| Kali Linux | REDTEAM | 2 | 4 GiB | 40 GiB | Existente |
| Ubuntu | LINUX | 2 | 4 GiB | 50 GiB | Existente |
| Wazuh | SOC | 4 | 8 GiB | 120 GiB | Planejado |
| Greenbone | SOC | A definir | 4-8 GiB | 60 GiB | Planejado |
| pfSense secundário | Gateway | A definir | 1 GiB | 10 GiB | Planejado |
| Gateway VPN alternativo | A definir | A definir | 512 MiB | 5 GiB | Planejado |
| REMnux | MALWARE | A definir | 4 GiB | 40 GiB | Planejado |
| FLARE-VM | MALWARE | A definir | 4-8 GiB | 80 GiB | Planejado |

A distribuição das cargas e os recursos das VMs do notebook
representam o dimensionamento de referência do projeto.

## Monitoramento de capacidade

- Consumo de CPU e memória.
- Disponibilidade de RAM no host.
- Utilização de swap.
- Latência e desempenho de armazenamento.
- Capacidade disponível para backups.
- Desempenho durante a execução de cada perfil.
