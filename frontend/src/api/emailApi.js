export async function draftEmail(payload) {
  const res = await fetch("http://localhost:8000/email/draft", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(payload)
  })
  return res.json()
}

export async function approveEmail(payload) {
  await fetch("http://localhost:8000/email/approve", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(payload)
  })
}
