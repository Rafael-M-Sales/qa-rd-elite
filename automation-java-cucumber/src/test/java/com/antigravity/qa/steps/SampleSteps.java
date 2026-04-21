package com.antigravity.qa.steps;

import com.antigravity.qa.hooks.Hooks;
import io.cucumber.java.pt.Dado;
import io.cucumber.java.pt.Então;
import org.junit.Assert;

public class SampleSteps {

    @Dado("que eu navego para a página {string}")
    public void queEuNavegoParaAPagina(String url) {
        Hooks.page.navigate(url);
    }

    @Então("o título da página deve conter {string}")
    public void oTituloDaPaginaDeveConter(String esperado) {
        String titulo = Hooks.page.title();
        Assert.assertTrue("Título está incorreto! Obtido: " + titulo, titulo.contains(esperado));
    }
}
