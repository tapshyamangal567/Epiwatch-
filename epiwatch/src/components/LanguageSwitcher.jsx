import { useTranslation } from "react-i18next";

function LanguageSwitcher() {
    const { i18n, t } = useTranslation();

    const changeLanguage = (lang) => {
        i18n.changeLanguage(lang);

        localStorage.setItem("lang", lang);
    };

    return (
        <div>
            <label>{t("language")}:</label>

            <select
                value={i18n.language}
                onChange={(e) => changeLanguage(e.target.value)}
            >
                <option value="en">English</option>
                <option value="hi">Hindi</option>
                <option value="te">Telugu</option>
            </select>
        </div>
    );
}

export default LanguageSwitcher;