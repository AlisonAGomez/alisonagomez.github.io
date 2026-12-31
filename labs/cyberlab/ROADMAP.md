# Roadmap de desenvolvimento

[Voltar ao projeto](README.md)

O desenvolvimento é organizado em 19 fases, com avanço
orientado por critérios de aceitação técnica.

## Fases

| Fase | Área | Conteúdo principal | Entrega prevista | Estado |
| --- | --- | --- | --- | --- |
| 01 | Virtualização | VMware, KVM, LXC, storage, snapshots e clones | Inventário, benchmark e restauração | Em andamento |
| 02 | Redes | TCP/IP, CIDR, ARP, NDP, VLAN, DHCP e DNS | Topologia e matriz de tráfego | Em andamento |
| 03 | Firewall | pfSense, NAT, VPN, estados, aliases e logs | Matriz de regras e validações | Em andamento |
| 04 | Linux | Debian, Ubuntu, systemd, SSH, permissões e storage | Procedimentos reproduzíveis | Em andamento |
| 05 | Active Directory | Samba AD, LDAP, Kerberos, DNS e GPO | Domínio e estações integradas | Planejado |
| 06 | Fundamentos de pentest | Escopo, metodologia e reconhecimento | Plano e relatório de avaliação | Planejado |
| 07 | Pentest de redes | Nmap, enumeração e vulnerabilidades | Achados e retestes | Planejado |
| 08 | Pentest web/API | OWASP, Burp, ZAP, DVWA e Juice Shop | Relatório de segurança web | Planejado |
| 09 | Segurança AD | BloodHound CE, Kerberos, ACL e privilégios | Análise de relações e permissões | Planejado |
| 10 | Vulnerabilidades | Greenbone, CVE, CVSS e priorização | Inventário de riscos e retestes | Planejado |
| 11 | SOC/SIEM | Wazuh, Sysmon, agentes e alertas | Coleta e investigação de eventos | Planejado |
| 12 | IDS/IPS | Suricata, Zeek e análise de tráfego | Detecções e validações | Planejado |
| 13 | Threat Hunting | Hipóteses, Sigma e MITRE ATT&CK | Investigações documentadas | Planejado |
| 14 | Purple Team | Integração entre avaliação e defesa | Exercícios e melhorias de detecção | Planejado |
| 15 | DFIR | Velociraptor, Autopsy e Volatility | Investigação e relatório técnico | Planejado |
| 16 | Malware | REMnux, FLARE-VM, Ghidra e YARA | Análise em ambiente isolado | Planejado |
| 17 | Threat Intelligence/SOAR | MISP, Shuffle e automação | Fluxos de enriquecimento e resposta | Planejado |
| 18 | DevSecOps | Docker, Trivy e Semgrep | Pipeline com controles de segurança | Planejado |
| 19 | Projeto integrado | Infraestrutura, avaliação, detecção e recuperação | Cenário integrado documentado | Planejado |

## Método de execução

~~~mermaid
flowchart TD
    A["Fundamentação"] --> B["Implantação"]
    B --> C["Exploração dos recursos"]
    C --> D["Hardening"]
    D --> E["Testes positivos e negativos"]
    E --> F["Troubleshooting"]
    F --> G["Recuperação"]
    G --> H["Documentação"]
    H --> I["Revisão prática"]
~~~

## Próximo marco

Concluir a infraestrutura básica, validar a persistência
das máquinas clonadas, executar a matriz de comunicação
entre segmentos e comprovar a recuperação de backups.

Após a aceitação dessa base, iniciar a implantação do
ambiente corporativo com Samba AD e estações de trabalho.
