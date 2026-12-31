# CyberLab

Laboratório de infraestrutura, redes e cibersegurança.

![Status](https://img.shields.io/badge/status-em%20implantação-orange)
![Proxmox](https://img.shields.io/badge/Proxmox-VE%209.3.1-E57000)
![pfSense](https://img.shields.io/badge/pfSense-CE-blue)
![Linux](https://img.shields.io/badge/Linux-Debian%20%7C%20Ubuntu-red)

**Autor:** Alison Gomez<br>
**Início do projeto:** Dezembro de 2026<br>
**Última atualização:** 31/12/2026

[Portfólio](https://alisonagomez.github.io/laboratorio.html)

## Sobre o projeto

O CyberLab é um laboratório distribuído entre dois computadores,
desenvolvido para estudar infraestrutura corporativa, administração
de sistemas, redes e cibersegurança por meio de implementações
práticas e cenários integrados.

O projeto combina virtualização, segmentação de redes, gerenciamento
de identidades, segurança ofensiva, monitoramento, investigação
digital e recuperação de ambientes.

## Arquitetura

~~~mermaid
flowchart TB
    subgraph Desktop["Desktop - Infraestrutura"]
        WIN["Windows 11"] --> VMware["VMware Workstation"]
        VMware --> PVE["Proxmox VE"]
        PVE --> PF["pfSense"]
        PF --> MGMT["MGMT"]
        PF --> AD["AD"]
        PF --> END["ENDPOINTS"]
        PF --> VUL["LAB-VUL"]
        PF --> DMZ["DMZ"]
    end

    subgraph Notebook["Notebook - Operações de segurança"]
        VM2["VMware Workstation"]
        VM2 -.-> GW["Gateway secundário"]
        GW -.-> RED["REDTEAM"]
        GW -.-> SOC["SOC"]
        GW -.-> LIN["LINUX"]
        MAL["MALWARE-LAB independente"]
    end

    PF -. VPN planejada .-> GW
~~~

As linhas tracejadas representam conexões previstas.

## Estado atual

| Componente | Situação |
| --- | --- |
| VMware e Proxmox VE | Implantados |
| Cinco bridges internas | Configuradas |
| pfSense | Implantado |
| DHCP, DNSSEC, NTP e NAT | Configurados |
| Hardening administrativo | Parcialmente validado |
| Debian VM900 | Instalado e testado |
| Debian VM901 | Clonado; validação pendente |
| Isolamento intersegmentos | Em validação |
| Kali Linux e Ubuntu | VMs existentes |
| Samba AD | Planejado |
| VPN entre os hosts | Planejada |
| SOC/SIEM | Planejado |
| Malware Lab | Planejado |
| Backup automatizado e restore | Planejados |

## Áreas de desenvolvimento

- Virtualização e administração de hypervisors.
- Redes TCP/IP, roteamento e segmentação.
- Firewalls e segurança de infraestrutura.
- Linux, Windows e Active Directory.
- Pentest de redes, aplicações web e APIs.
- Gestão de vulnerabilidades.
- SOC, SIEM, IDS/IPS e Threat Hunting.
- Purple Team e resposta a incidentes.
- DFIR e análise de malware.
- Threat Intelligence, SOAR e DevSecOps.

## Documentação

| Documento | Conteúdo |
| --- | --- |
| [Arquitetura](ARCHITECTURE.md) | Camadas de virtualização e distribuição das cargas |
| [Inventário](INVENTORY.md) | Hardware, VMs e recursos |
| [Redes](NETWORK.md) | Segmentação e políticas de comunicação |
| [Validações](VALIDATION.md) | Testes executados e pendências |
| [Roadmap](ROADMAP.md) | 19 fases de desenvolvimento |
| [Changelog](CHANGELOG.md) | Evolução do projeto |
| [Acervo visual](../../assets/img/labs/cyberlab/README.md) | Imagens e evidências |

## Metodologia

Fundamentação, implantação, hardening, validação, troubleshooting,
recuperação e documentação.

A evolução do projeto é registrada por meio de testes reproduzíveis,
resultados observados e critérios de aceitação.
