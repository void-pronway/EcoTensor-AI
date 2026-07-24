export default function Loading() {
  return (
    <main className="min-h-screen p-6 md:p-10">
      <div className="mx-auto max-w-7xl space-y-6">
        <div className="skeleton h-10 w-72 rounded-xl" />
        <div className="grid gap-4 md:grid-cols-4">{Array.from({ length: 4 }).map((_, i) => <div key={i} className="skeleton h-32 rounded-2xl" />)}</div>
        <div className="skeleton h-[28rem] rounded-3xl" />
      </div>
    </main>
  );
}
