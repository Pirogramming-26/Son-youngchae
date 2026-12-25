/*
    [요구사항 메모]
    결과 이미지 : success.png, fail.png를 #game-result-img에 출력
    버튼 이벤트 : .submit-button의 onclick으로 연결된 check_numbers()를 통해 게임 실행

    [로직 설계]
    정답 숫자 3개
    -> 3자리 배열 선언 루프 돌면서 랜덤한 숫자 부여
    
    중복 처리
    -> 이미 숫자가 리스트 내에 있으면 건너뛰기
    -> 배열에 push하면서 그 길이가 3을 안 넘게 루프 설정
    
    입력 숫자 3개 
    -> HTML의 input을 돌면서 value랑 인덱스 추출
    -> 확인을 했을 때는(check_numbers()) 빈 문자열로 각각 초기화

    judge() 함수
    스트라이크와 볼을 판정하는 함수. 인풋 3개를 전부 돌면서
    a. 아웃 판정
        입력 숫자 중 하나도 맞지 않는 경우 아웃
        -> 사실 S랑 B가 모두 0인 경우랑 동일하니 따로 구분 X
    b. 스트라이크 판정, 볼 판정 -> 함수로 분리
        입력한 숫자 루프를 돌면서
        i. 같은 인덱스에서 일치하면 스트라이크 카운트 증가
        ii. 아닌 경우, 일치하는 숫자가 있는 경우 볼 카운트 증가

    check_numbers() 함수
    1. 입력값 갖고 오기
    2. 빈칸 검사 및 초기화
    3. 판별 결과 출력
    4. 시도 횟수 차감
    5. 승패 판정 및 버튼 비활성화 (*승리 조건 먼저 판별*)
    6. input 초기화

*/

//초기 변수 설정
let remaining_attempts;
let answer = []

//요소 가져오기
const input = document.querySelectorAll(".input-field")
const attempts = document.querySelector("#attempts")
const submit_button = document.querySelector(".submit-button")
const result_img = document.querySelector("#game-result-img")
const results = document.querySelector("#results")

//초기화 함수
function init_game(){

    //결과 이미지, 시도 횟수, 인풋, 결과창 초기화
    result_img.removeAttribute("src")
    remaining_attempts = 9;
    attempts.textContent = remaining_attempts
    for (const num of input) {num.value = ""}
    results.innerHTML = ""
    
    //정답 생성
    answer = []
    while(answer.length < 3) {
        const num = Math.floor(Math.random()*10)
        
        if(!answer.includes(num)){
            answer.push(num)
        }
    }
    
    //버튼 활성화
    submit_button.disabled = false
}

//스트라이크, 볼 판정 함수
function judge(answer, numbers){
    let strike = 0
    let ball = 0

    for(let i=0; i<3; i++) {
        if (numbers[i] === answer[i]) {
            strike++
        }
        else if (answer.includes(numbers[i])) {
            ball++
        }
    }

    return [strike, ball]
}

//판정 함수
function check_numbers() {

    //클릭 이벤트 발생 시 빈 입력 검사 후 입력값 갖고 오기
    let numbers = []
    for (const num of input) {
        if(num.value === "") {
            for(const field of input){
                field.value = ""
            }
            return
        }
        
        numbers.push(Number(num.value))
    }

    //판별 결과 출력
    const result = judge(answer, numbers)
    const strike = result[0]
    const ball = result[1]

    if(strike === 0 && ball === 0){
        results.innerHTML += `
            <div class="check-result">
                <div class="left">${numbers.join(" ")}</div>
                <div class="right">
                    <span class="num-result out">O</span>
                </div>
            </div>
        `
    }
    else {
        results.innerHTML += `
            <div class="check-result">
                <div class="left">${numbers.join(" ")}</div>
                <div class="right">
                    ${strike} <span class="num-result strike">S</span>
                    ${ball} <span class="num-result ball">B</span>
                </div>
            </div>
        `
    }

    //시도 횟수 차감
    remaining_attempts--
    attempts.textContent = remaining_attempts

    //승패 판정
    if (strike === 3) {
        result_img.src = "./success.png"
        submit_button.disabled = true
    }
    else if (remaining_attempts===0) {
        result_img.src = "./fail.png"
        submit_button.disabled = true
    }

    // 입력 필드 초기화
    for(const num of input){
        num.value = ""
    }
}

//초기화 진행
init_game()