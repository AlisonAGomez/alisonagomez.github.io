# Redes e segmentação

[Voltar ao projeto](README.md)

## Redes do desktop

| Bridge | Segmento | Finalidade | Estado |
| --- | --- | --- | --- |
| vmbr0 | WAN | Comunicação externa via NAT VMware | Configurada |
| vmbr1 | MGMT | Gerenciamento e administração | Configurada |
| vmbr2 | AD | Identidade e serviços de domínio | Configurada |
| vmbr3 | ENDPOINTS | Estações de trabalho | Configurada |
| vmbr4 | LAB-VUL | Aplicações e sistemas vulneráveis | Configurada |
| vmbr5 | DMZ | Serviços segregados | Configurada |

## Redes previstas no notebook

| Segmento | Finalidade |
| --- | --- |
| REDTEAM | Kali Linux e ferramentas de avaliação |
| SOC | SIEM e gestão de vulnerabilidades |
| LINUX | Ubuntu e serviços Linux |
| MALWARE | Análise estática e dinâmica |

## Serviços de rede

O pfSense concentra o roteamento entre segmentos,
a resolução DNS, o DHCP seletivo, a sincronização
de horário e as políticas de firewall.

| Serviço | Situação |
| --- | --- |
| Interfaces e roteamento | Configurados |
| DHCP seletivo | Configurado |
| DNSSEC | Configurado e testado |
| NTP | Configurado |
| NAT | Configurado |
| Regras de firewall | Configuradas; validação parcial |
| VPN | Planejada |
| DNS integrado ao Samba AD | Planejado |

## Política de comunicação

A arquitetura adota negação por padrão e permissões
específicas conforme a finalidade de cada segmento.

O segmento LAB-VUL foi projetado sem NAT de saída.

O firewall do Proxmox e o pfSense possuem funções
complementares: proteção do hypervisor e controle
do tráfego roteado, respectivamente.

O tráfego entre máquinas na mesma bridge não atravessa
necessariamente o pfSense. Esse cenário requer controles
e testes específicos.

## Integração com Active Directory

Os futuros clientes de domínio utilizarão o DNS do Samba AD.

A resolução externa será encaminhada ao resolvedor definido
para a infraestrutura, com encaminhamento condicional
para o domínio interno quando necessário.

## VPN

A integração futura deverá contemplar:

- Autenticação e gerenciamento de chaves.
- Rotas específicas do laboratório.
- Controle de comunicação entre segmentos.
- Testes de MTU e conectividade.
- Monitoramento e revogação de acesso.
- Validação do isolamento do segmento MALWARE.

## Validação de isolamento

A matriz de aceitação contempla os 20 pares direcionais
possíveis entre os cinco segmentos internos do desktop.

Cada teste deverá registrar origem, destino, serviço,
resultado esperado, resultado observado e evidência.

A matriz completa permanece pendente.
