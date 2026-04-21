package com.antigravity.qa.pages;

import com.microsoft.playwright.Page;
import com.antigravity.qa.hooks.Hooks;

public abstract class BasePage {
    protected Page page;

    public BasePage() {
        this.page = Hooks.page;
    }

    public void navigateTo(String url) {
        page.navigate(url);
    }
}
