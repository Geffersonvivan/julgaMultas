# GITHUB Comandos

Para salvar uma nova versão do JULGAMULTAS no GitHub no futuro, execute os três comandos abaixo em ordem no Terminal:

### 1. Preparar tudo (Adicionar ao pacote)

Este comando adiciona todos os arquivos novos ou alterados na "caixa de envio". O ponto `.` significa "tudo".

```bash
git add .
```

### 2. Rotular a caixa (Criar o Commit)

Este comando fecha a caixa de envio e coloca uma etiqueta nela dizendo o que tem dentro. Você sempre deve mudar o texto entre as aspas `" "` para descrever o que você fez de novo.

```bash
git commit -m "Adicionado TinyMCE e corrigido footer do PDF"
```

### 3. Enviar para a Nuvem (Push)

Este comando pega a caixa que você embalou e envia para os servidores do GitHub nas nuvens.

```bash
git push
```

---

## Comandos Extras de Resgate

**Para ver o que foi modificado e ainda não foi empacotado:**

```bash
git status
```

**Para baixar alterações caso você (ou eu) tenhamos modificado o código direto lá no site do GitHub (Traz a nuvem de volta pro seu PC):**

```bash
git pull
```
