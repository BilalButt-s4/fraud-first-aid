export type Health = {
  api: "up";
  ollama: "up" | "down";
  model: string;
  model_ready: boolean;
};
