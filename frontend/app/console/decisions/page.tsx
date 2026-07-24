import { Suspense } from "react";
import { DecisionCenter } from "@/features/decisions/decision-center";

export default function Page() {
  return <Suspense fallback={<div className="skeleton h-[42rem] rounded-3xl" />}><DecisionCenter /></Suspense>;
}
