package com.antigravity.qa.hooks;

import com.antigravity.qa.factory.BrowserFactory;
import com.microsoft.playwright.Page;
import io.cucumber.java.After;
import io.cucumber.java.Before;
import io.cucumber.java.Scenario;

public class Hooks {
    public static Page page;

    @Before
    public void setup() {
        page = BrowserFactory.getPage();
    }

    @After
    public void tearDown(Scenario scenario) {
        if (scenario.isFailed()) {
            byte[] screenshot = page.screenshot(new Page.ScreenshotOptions().setFullPage(true));
            scenario.attach(screenshot, "image/png", "Screenshot on Failure");
        }
        BrowserFactory.close();
    }
}
