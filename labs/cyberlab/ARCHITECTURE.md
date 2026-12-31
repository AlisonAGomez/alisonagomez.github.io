# Arquitetura do CyberLab

[Voltar ao projeto](README.md)

## Visão geral

A arquitetura distribui as cargas entre dois computadores físicos.

O desktop concentra a infraestrutura virtualizada e os serviços
corporativos. O notebook concentra ferramentas de segurança,
monitoramento, análise e investigação.

## Desktop

~~~mermaid
flowchart TD
    HW["Desktop físico"] --> OS["Windows 11"]
    OS --> VMWARE["VMware Workstation 25.0.1"]
    VMWARE --> PVE["Proxmox VE 9.3.1"]
    PVE --> WAN["Bridge WAN / NAT VMware"]
    WAN --> PF["pfSense CE"]
    PF --> MGMT["MGMT"]
    PF --> AD["AD"]
    PF --> EP["ENDPOINTS"]
    PF --> VUL["LAB-VUL"]
    PF --> DMZ["DMZ"]

    MGMT --> D900["Debian VM900"]
    AD -.-> SAMBA["Samba AD"]
    EP -.-> D901["Debian VM901"]
    EP -.-> W11["Windows 11"]
    VUL -.-> TARGET["Metasploitable / DVWA / Juice Shop"]
    DMZ -.-> NGINX["Nginx"]
~~~

### Virtualização aninhada

O Proxmox VE é executado como máquina virtual dentro do VMware
Workstation, utilizando virtualização assistida por hardware.

| Recurso | Configuração |
| --- | --- |
| Hypervisor | Proxmox VE 9.3.1 |
| Kernel registrado | 7.0.14-37-pve |
| CPU virtual | 4 vCPU |
| Memória | 8 GiB |
| Disco virtual | 300 GiB, dinâmico |
| Virtualização interna | KVM e LXC |
| Rede externa | NAT VMware |

O pfSense atua como gateway das redes internas. O firewall do
Proxmox protege a camada de gerenciamento do hypervisor.

## Notebook

~~~mermaid
flowchart TD
    HW["Lenovo LOQ"] --> VM["VMware Workstation"]

    VM --> KALI["Kali Linux existente"]
    VM --> UBUNTU["Ubuntu existente"]

    VM -.-> GW["Gateway secundário"]
    GW -.-> RED["REDTEAM"]
    GW -.-> SOC["SOC"]
    GW -.-> LIN["LINUX"]

    RED -.-> PENTEST["Ferramentas de pentest"]
    SOC -.-> WAZUH["Wazuh"]
    SOC -.-> GREEN["Greenbone"]
    LIN -.-> SERVICES["Serviços Linux"]

    subgraph Isolated["Ambiente independente planejado"]
        MAL["MALWARE-LAB"]
        MAL -.-> REM["REMnux"]
        MAL -.-> FLARE["FLARE-VM"]
    end

    VM -.-> MAL
~~~

## Integração entre os hosts

A integração futura será realizada por VPN entre os gateways,
com rotas limitadas aos segmentos definidos para o laboratório.

WireGuard, OpenVPN e IPsec serão avaliados antes da escolha.

O segmento de análise de malware permanecerá independente
da VPN e das demais redes.

## Perfis de execução

| Perfil | Cargas principais |
| --- | --- |
| Infraestrutura | pfSense, Samba AD e endpoint |
| Pentest web | pfSense, alvo vulnerável e Kali |
| SOC | Wazuh e conjunto reduzido de agentes |
| Vulnerabilidades | Greenbone e alvos de avaliação |
| DFIR | Ferramentas de investigação sob demanda |
| Malware | Ambiente dedicado e isolado |

Os perfis permitem alternar cargas conforme a capacidade
de processamento, memória e armazenamento disponível.

## Dependências

A implantação de serviços corporativos depende da conclusão
dos testes de segmentação e recuperação.

A implantação de cargas vulneráveis depende da validação
dos controles de isolamento.

A integração entre os hosts depende da configuração e dos
testes do gateway secundário e da VPN.
