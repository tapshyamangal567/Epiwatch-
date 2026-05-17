import i18n from "i18next";
import { initReactI18next } from "react-i18next";

import enTranslation from "./locales/en/common.json";
import hiTranslation from "./locales/hi/common.json";
import teTranslation from "./locales/te/common.json";

i18n.use(initReactI18next).init({
    resources: {
        en: {
            translation: enTranslation,
        },

        hi: {
            translation: hiTranslation,
        },

        te: {
            translation: teTranslation,
        },
    },

    lng: localStorage.getItem("lang") || "en",

    fallbackLng: "en",

    interpolation: {
        escapeValue: false,
    },
});

export default i18n;