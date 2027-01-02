const searchForm = document.querySelector('#search_form');
const searchInput = document.querySelector('#search_input');
const sortSelect = document.querySelector('#sort_select');
const ideaList = document.querySelector('#idea_list');

let searchTimer;
let controller;


async function loadIdeas(url, updateHistory = true) {
    if (controller) {
        controller.abort();
    }

    controller = new AbortController();

    try {
        const response = await fetch(url, {
            headers: {
                'X-Requested-With': 'XMLHttpRequest',
            },
            signal: controller.signal,
        });

        if (!response.ok) {
            throw new Error('목록 조회 실패');
        }

        const html = await response.text();

        ideaList.innerHTML = html;

        if (updateHistory) {
            history.pushState(null, '', url);
        }

    } catch (error) {
        if (error.name !== 'AbortError') {
            console.error(error);
            window.location.href = url;
        }
    }
}


function updateList() {
    const params = new URLSearchParams(
        new FormData(searchForm)
    );

    params.delete('page');

    const url = `${window.location.pathname}?${params.toString()}`;

    loadIdeas(url);
}


if (searchForm && ideaList) {
    // 검색창 입력
    searchInput.addEventListener('input', () => {
        clearTimeout(searchTimer);

        searchTimer = setTimeout(() => {
            updateList();
        }, 300);
    });


    // 검색 버튼 및 엔터
    searchForm.addEventListener('submit', (event) => {
        event.preventDefault();

        clearTimeout(searchTimer);
        updateList();
    });


    // 정렬 변경
    sortSelect.addEventListener('change', () => {
        clearTimeout(searchTimer);
        updateList();
    });


    // 페이지네이션
    ideaList.addEventListener('click', (event) => {
        const pageLink = event.target.closest('.page_link');

        if (!pageLink) return;

        event.preventDefault();

        clearTimeout(searchTimer);
        loadIdeas(pageLink.href);
    });


    // 브라우저 뒤로가기 및 앞으로 가기
    window.addEventListener('popstate', () => {
        clearTimeout(searchTimer);

        const params = new URLSearchParams(
            window.location.search
        );

        searchInput.value = params.get('q') || '';
        sortSelect.value = params.get('sort') || 'latest';

        loadIdeas(window.location.href, false);
    });
}