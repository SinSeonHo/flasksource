// 검색버튼 클릭 시 form submit 중지
// searchForm 안 page 값을 1로 변경 후 submit

const searchForm = document.querySelector("#searchForm");

searchForm.addEventListener("submit", (e) => {
  e.preventDefault();

  searchForm.page.value = 1;
  searchForm.submit();
});
