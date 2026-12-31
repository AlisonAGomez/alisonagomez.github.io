# CyberLab — Imagens e evidências

Acervo visual do laboratório de infraestrutura e cibersegurança.

## Organização

| Diretório | Conteúdo |
| --- | --- |
| hardware | Fotografias dos equipamentos físicos |
| topology | Diagramas de arquitetura e topologia |
| virtualization | Capturas do Proxmox VE e VMware |
| network | Interfaces, firewall, segmentação e VPN |
| security | SIEM, SOC e ferramentas de segurança |
| evidence | Resultados de testes e investigações |

## Adição de imagens

1. Armazenar a imagem no diretório correspondente.
2. Utilizar nomes descritivos em letras minúsculas.
3. Preferir WebP para fotografias e PNG para capturas técnicas.
4. Revisar informações sensíveis antes da publicação.
5. Adicionar o elemento figure em laboratorio.html, entre os marcadores CYBERLAB-GALLERY-START e CYBERLAB-GALLERY-END.

## Modelo HTML

```html
<figure>
  <a href="assets/img/labs/cyberlab/virtualization/proxmox-overview.webp"
     target="_blank" rel="noopener noreferrer">
    <img src="assets/img/labs/cyberlab/virtualization/proxmox-overview.webp"
         alt="Painel de gerenciamento do Proxmox VE"
         width="1280" height="800" loading="lazy">
  </a>
  <figcaption>
    <strong>Proxmox VE</strong>
    Painel de gerenciamento do ambiente virtualizado.
  </figcaption>
</figure>
```

Ajustar as dimensões para corresponder ao arquivo real.
O modelo acima é apenas uma referência de implementação.