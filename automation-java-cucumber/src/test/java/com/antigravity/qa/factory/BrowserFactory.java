package com.antigravity.qa.factory;

import com.microsoft.playwright.*;
import java.util.HashMap;
import java.util.Map;

/**
 * BrowserFactory - Demonstração de Engenharia (D) aplicada ao QA.
 * Responsável por gerenciar as instâncias de browser de forma eficiente.
 */
public class BrowserFactory {
    private static ThreadLocal<Browser> browser = new ThreadLocal<>();
    private static ThreadLocal<Playwright> playwright = new ThreadLocal<>();
    private static ThreadLocal<BrowserContext> context = new ThreadLocal<>();
    private static ThreadLocal<Page> page = new ThreadLocal<>();

    public static Page getPage() {
        if (playwright.get() == null) {
            Playwright pw = Playwright.create();
            playwright.set(pw);
            
            Browser b = pw.chromium().launch(new BrowserType.LaunchOptions().setHeadless(false));
            browser.set(b);
            
            BrowserContext ctx = b.newContext(new Browser.NewContextOptions().setViewportSize(1280, 720));
            context.set(ctx);
            
            page.set(ctx.newPage());
        }
        return page.get();
    }

    public static void close() {
        if (page.get() != null) page.get().close();
        if (context.get() != null) context.get().close();
        if (browser.get() != null) browser.get().close();
        if (playwright.get() != null) playwright.get().close();
        
        page.remove();
        context.remove();
        browser.remove();
        playwright.remove();
    }
}
