import Config

config :life_core,
  workers: [
    %{
      id: "c",
      language: :c,
      command: ["./main.exe"],
      cd: "../workers/c"
    },
    %{
      id: "go",
      language: :go,
      command: ["./go.exe"],
      cd: "../workers/go"
    },
    %{
      id: "java",
      language: :java,
      command: ["./.jdk/bin/java.exe", "-jar", "app/build/libs/app.jar"],
      cd: "../workers/java"
    },
    %{
      id: "nodejs",
      language: :nodejs,
      command: ["node", "index.js"],
      cd: "../workers/nodejs"
    },
    %{
      id: "python",
      language: :python,
      command: ["python", "./main.py"],
      cd: "../workers/python"
    },
    %{
      id: "ruby",
      language: :ruby,
      command: ["ruby", "./main.rb"],
      cd: "../workers/ruby"
    },
    %{
      id: "rust",
      language: :rust,
      command: ["./target/release/life-rust-worker.exe"],
      cd: "../workers/rust"
    },
    %{
      id: "umm",
      language: :umm,
      command: ["python", "run.py"],
      cd: "../workers/umm"
    }
  ]
