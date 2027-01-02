// 토큰 가져오기
function getCsrfToken() {
    return document.querySelector(
        '[name=csrfmiddlewaretoken]'
    ).value;
}


// AJAX POST 요청
async function sendPost(url, data = {}) {
    const response = await fetch(url, {
        method: 'POST',
        headers: {
            'X-CSRFToken': getCsrfToken(),
            'X-Requested-With': 'XMLHttpRequest',
        },
        body: new URLSearchParams(data),
    });

    // 비로그인 사용자 로그인 페이지 이동
    if (response.redirected) {
        const loginUrl = new URL(response.url);

        loginUrl.searchParams.set(
            'next',
            window.location.pathname + window.location.search
        );

        window.location.href = loginUrl.href;
        return null;
    }

    if (!response.ok) {
        throw new Error('요청 처리에 실패했습니다.');
    }

    return response.json();
}


// 이벤트 위임
document.addEventListener('click', async (event) => {
    const starButton = event.target.closest('.star_btn');
    const interestButton = event.target.closest('.interest_btn');

    // 찜하기
    if (starButton) {
        event.preventDefault();

        if (starButton.disabled) return;

        starButton.disabled = true;

        try {
            const data = await sendPost(starButton.dataset.url);

            if (!data) return;

            starButton.classList.toggle(
                'active',
                data.is_starred
            );

            starButton.setAttribute(
                'aria-pressed',
                String(data.is_starred)
            );

            const container = starButton.closest('[data-idea-id]');
            const count = container?.querySelector('.star_count');

            if (count) {
                count.textContent = data.star_count;
            }

            // 마이페이지 찜 개수 및 목록 갱신
            const starredCount = document.querySelector('#starred_count');

            if (starredCount) {
                const currentCount = Number(starredCount.textContent);

                starredCount.textContent = data.is_starred
                    ? currentCount + 1
                    : Math.max(0, currentCount - 1);
            }

            if (
                !data.is_starred &&
                document.querySelector('[data-tab="starred"]')
            ) {
                const response = await fetch(window.location.href);

                if (!response.ok) {
                    throw new Error('마이페이지 갱신 실패');
                }

                const html = await response.text();

                const parser = new DOMParser();
                const doc = parser.parseFromString(html, 'text/html');

                const updatedList = doc.querySelector('.mypage_list');

                if (updatedList) {
                    document.querySelector('.mypage_list').innerHTML =
                        updatedList.innerHTML;
                }
            }

        } catch (error) {
            console.error(error);
            alert('찜하기 처리에 실패했습니다.');
        } finally {
            starButton.disabled = false;
        }
    }


    // 관심도 조절
    if (interestButton) {
        event.preventDefault();

        const control = interestButton.closest('.interest_control');

        if (control.dataset.loading === 'true') return;

        control.dataset.loading = 'true';

        try {
            const data = await sendPost(
                interestButton.dataset.url,
                {
                    action: interestButton.dataset.action,
                }
            );

            if (!data) return;

            control.querySelector(
                '.interest_value'
            ).textContent = data.interest;

        } catch (error) {
            console.error(error);
            alert('관심도 변경에 실패했습니다.');
        } finally {
            control.dataset.loading = 'false';
        }
    }
});