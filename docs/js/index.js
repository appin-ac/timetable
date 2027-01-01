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

const buttons2 = document.querySelectorAll(".tab-button2");
const contents2 = document.querySelectorAll(".tab-content2");

buttons2.forEach(button2 => {
    button2.addEventListener("click", () => {

        // すべての選択状態を解除
        buttons2.forEach(b => b.classList.remove("active"));
        contents2.forEach(c => c.classList.remove("active"));

        // クリックされたタブを選択
        button2.classList.add("active");

        // 対応するコンテンツを表示
        const target2 = button2.dataset.tab;
        document.getElementById(target2).classList.add("active");
    });
});

const maps = ["railmap_simple", "railmap_all"];

maps.forEach(id => {
    const map = document.getElementById(id);

    map.addEventListener("load", () => {
        svgPanZoom(map, {
            zoomEnabled: true,
            controlIconsEnabled: true,
            fit: true,
            center: true,
            minZoom: 0.5,
            maxZoom: 10,        
            // // タッチ操作を有効化
            // mouseEvents: true,
            // preventMouseEventsDefault: true

        });
    });
});