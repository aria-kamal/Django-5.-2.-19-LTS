window.addEventListener("scroll", function () {
    const nav = document.getElementById("myNav");
    const scroll = window.scrollY;

    document.getElementById("myBody").style.marginTop = (-100 - 0.5*scroll) + "px";

    if (scroll >= 300) {
        nav.classList.remove("bg-transparent");
        nav.classList.add("bg-black", "shadow");
    } else {
        nav.classList.remove("bg-black", "shadow");
        nav.classList.add("bg-transparent");
    }
});