let qaData = [];

async function loadQA() {
  try {
    const res = await fetch('qa.json');
    qaData = await res.json();
    renderQA();
  } catch (e) {
    console.error("Failed to load qa.json", e);
    document.getElementById('qa-list').innerHTML = 
      `<div class="text-zinc-500 text-sm">Q&A data not found. Run the research agent to populate.</div>`;
  }
}

function renderQA() {
  const container = document.getElementById('qa-list');
  container.innerHTML = '';

  qaData.forEach((item, index) => {
    const div = document.createElement('div');
    div.className = `qa-item bg-zinc-900 border border-zinc-800 rounded-2xl p-5 cursor-pointer`;
    div.innerHTML = `
      <div class="flex justify-between items-start">
        <div class="font-medium pr-4">${item.q}</div>
        <div class="text-xs text-zinc-500 mt-1 shrink-0">→</div>
      </div>
      <div class="answer mt-3 text-zinc-400 hidden" id="answer-${index}">
        ${item.a}
      </div>
    `;
    
    div.onclick = () => {
      const answerEl = document.getElementById(`answer-${index}`);
      answerEl.classList.toggle('hidden');
    };
    
    container.appendChild(div);
  });
}

function showAddQuestionModal() {
  document.getElementById('modal').classList.remove('hidden');
  document.getElementById('modal').classList.add('flex');
}

function hideModal() {
  document.getElementById('modal').classList.add('hidden');
  document.getElementById('modal').classList.remove('flex');
}

function submitQuestion() {
  const textarea = document.getElementById('new-question');
  const question = textarea.value.trim();
  
  if (!question) return;

  // For now, just alert. In future this can create a GitHub issue or PR.
  alert(`Thanks! Your question has been noted:\n\n"${question}"\n\nWe'll add it to the research log shortly.`);
  
  hideModal();
  textarea.value = '';
}

// Initialize
loadQA();