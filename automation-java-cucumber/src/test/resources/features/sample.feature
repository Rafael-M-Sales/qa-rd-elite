# language: pt
Funcionalidade: Validação de Landing Page do Cliente
  Como um analista de QA/R+D
  Quero validar a estabilidade básica da página de demonstração
  Para garantir que a "Release" está pronta para homologação

  @smoke @release
  Cenário: Validar título da página inicial
    Dado que eu navego para a página "https://www.google.com"
    Então o título da página deve conter "Google"
