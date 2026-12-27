const buttons = document.querySelectorAll(".tab-button");
const contents = document.querySelectorAll(".tab-content");

buttons.forEach(button => {
    button.addEventListener("click", () => {

        // すべての選択状態を解除
        buttons.forEach(b => b.classList.remove("active"));
        contents.forEach(c => c.classList.remove("active"));

        // クリックされたタブを選択
        button.classList.add("active");

        // 対応するコンテンツを表示
        const target = button.dataset.tab;
        document.getElementById(target).classList.add("active");
    });
});